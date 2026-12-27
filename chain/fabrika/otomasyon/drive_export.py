"""Doğrulanmış SP03 çıktılarını özgün 17 Linear kategorisine ayır; kaynak baytlarına dokunma."""
import hashlib
import json
from pathlib import Path
import os
from collections import defaultdict
import zipfile

def read(path):
    return json.loads(path.read_text(encoding="utf-8"))

def sha(data):
    return hashlib.sha256(data).hexdigest()

def write_json(data):
    return (json.dumps(data,ensure_ascii=False,sort_keys=True,indent=2)+"\n").encode()

def put(zip_, name, data):
    info = zipfile.ZipInfo(name, (1980,1,1,0,0,0))
    info.create_system = 3
    info.external_attr = 0o100644 << 16
    zip_.writestr(info, data)

root=Path(os.environ["RUNNER_TEMP"])
source=Path("chain")
out=root/"drive-export"
out.mkdir()
audit=read(root/"verified/sp03-sonuc.json")
accepted=root/"accepted"
report=read(accepted/"report.json")
acceptance=read(accepted/"kabul.json")
sp03=read(source/"fabrika/sp03-katalog.json")
index=read(source/"fabrika/otomasyon/linear-index.json")
assert audit["complete"] and audit["status_counts"]=={"passed":346}
assert audit["vectors_passed"]==audit["vectors_total"]==9398 and not audit["judgment_archive_mismatches"]
assert acceptance["status_counts"]=={"passed":221} and acceptance["isolation_checks"]==19
skills={r["id"]:r for r in audit["rows"]}
ready={r["task_id"]:r for r in report["tasks"] if r["status"]=="plan_validated"}
assert len(skills)==346 and all(r["status"]=="passed" for r in skills.values())
assert len(ready)==221 and {r["task_id"] for r in acceptance["tasks"]}==set(ready)
assert all(r["status"]=="passed" for r in acceptance["tasks"])
categories=[["Ofis ve Belge İşleri","ofis-ve-belge-isleri"],["Dosya ve Cihaz Yönetimi","dosya-ve-cihaz-yonetimi"],["İnternet ve Bilgi","internet-ve-bilgi"],["Dil ve İletişim","dil-ve-iletisim"],["Matematik ve Hesaplama","matematik-ve-hesaplama"],["Görsel Tasarım","gorsel-tasarim"],["Ses ve Video","ses-ve-video"],["Yazılım Geliştirme","yazilim-gelistirme"],["Veri Yönetimi","veri-yonetimi"],["Kişisel Organizasyon","kisisel-organizasyon"],["Ekonomi ve İşletme","ekonomi-ve-isletme"],["Eğitim","egitim"],["Mühendislik ve Bilim","muhendislik-ve-bilim"],["Sağlık ve Erişilebilirlik","saglik-ve-erisilebilirlik"],["Ağ ve Güvenlik","ag-ve-guvenlik"],["Coğrafya ve Ulaşım","cografya-ve-ulasim"],["Akıllı Cihazlar","akilli-cihazlar"]]
refs=defaultdict(set)
task_refs={}
for task in sp03["tasks"]:
    tid=task["task_id"]
    category=int(tid.split(".")[0])
    operations={x["id"] for x in task["operations"] if x["kind"]=="function"}
    task_refs[tid]=operations
    for name in operations:
        refs[name].add(category)
assert set(refs)==set(skills)
common=sorted(n for n,v in refs.items() if len(v)>1)
skill_bytes={}
for name,row in skills.items():
    archive=source/"catalog"/row["archive"]
    data=archive.read_bytes()
    assert sha(data)==row["sha256"],name
    skill_bytes[name]=data
plan_bytes={}
for tid,row in ready.items():
    data=(accepted/row["plan"]).read_bytes()
    assert sha(data)==row["sha256"],tid
    plan_bytes[tid]=data
    plan=json.loads(data)
    for step in plan["steps"]:
        skill=step["skill"]
        assert skill["name"] in skills and skill["archive_sha256"]==skills[skill["name"]]["sha256"],tid
summary={"project":"P-PAT-6","skill_count":346,"automation_count":221,
         "shared_skill_count":len(common),"categories":[],
         "source_commit":"a2c490d16b6f5ddce6aa2b16b61d2aa6bb9c7bc1",
         "acceptance_commit":"1b306c16432a042eb8105276e262cecc611f877d"}
with zipfile.ZipFile(out/"00-ortak-beceriler.zip","w") as z:
    for name in common:
        put(z,"catalog/"+skills[name]["archive"],skill_bytes[name])
    put(z,"esleme.json",write_json([{"id":name,"archive":skills[name]["archive"],"sha256":skills[name]["sha256"],
                                     "categories":sorted(refs[name])} for name in common]))
for i,(title,slug) in enumerate(categories,1):
    exclusive=sorted(n for n,v in refs.items() if v=={i})
    shared=sorted(n for n,v in refs.items() if i in v and len(v)>1)
    tasks=sorted((tid for tid in ready if int(tid.split(".")[0])==i),key=lambda tid:tuple(map(int,tid.split("."))))
    info={"category":i,"title":title,"coordinator_issue":index["categories"][i-1]["coordinator_issue"],
          "exclusive_skills":[{"id":n,"archive":skills[n]["archive"],"sha256":skills[n]["sha256"]} for n in exclusive],
          "shared_skills":[{"id":n,"archive":skills[n]["archive"],"sha256":skills[n]["sha256"],
                            "location":"00-ortak-beceriler.zip"} for n in shared],
          "automations":[{"task_id":tid,"file":ready[tid]["plan"],"sha256":ready[tid]["sha256"],
                          "skill_ids":sorted(task_refs[tid])} for tid in tasks]}
    filename=f"{i:02d}-{slug}.zip"
    with zipfile.ZipFile(out/filename,"w") as z:
        for name in exclusive:
            put(z,"catalog/"+skills[name]["archive"],skill_bytes[name])
        for tid in tasks:
            put(z,"plans/"+ready[tid]["plan"],plan_bytes[tid])
        put(z,"esleme.json",write_json(info))
    summary["categories"].append({"category":i,"title":title,"file":filename,"skills":len(exclusive),
                                  "shared_refs":len(shared),"automations":len(tasks)})
assert sum(c["skills"] for c in summary["categories"])+len(common)==346
assert sum(c["automations"] for c in summary["categories"])==221
# Check every archive/plan from the actual ZIP bytes, and no duplicates.
packed_skills={}
packed_plans={}
for path in sorted(out.glob("*.zip")):
    with zipfile.ZipFile(path) as z:
        for name in z.namelist():
            if name.startswith("catalog/"):
                assert name not in packed_skills
                packed_skills[name]=sha(z.read(name))
            if name.startswith("plans/"):
                assert name not in packed_plans
                packed_plans[name]=sha(z.read(name))
assert packed_skills=={"catalog/"+r["archive"]:r["sha256"] for r in skills.values()}
assert packed_plans=={"plans/"+r["plan"]:r["sha256"] for r in ready.values()}
summary["zip_sha256"]={p.name:sha(p.read_bytes()) for p in sorted(out.glob("*.zip"))}
(out/"00-kategori-indeksi.json").write_bytes(write_json(summary))
(out/"00-kabul-beceriler.json").write_bytes((root/"verified/sp03-sonuc.json").read_bytes())
(out/"00-kabul-otomasyonlar.json").write_bytes((accepted/"kabul.json").read_bytes())
lines=["# SkillPack SP03 — üretilmiş ve doğrulanmış dosyalar", "",
       "Kaynak: Linear P-PAT-6; 17 kategori. 346 gerçek ZIP beceri arşivi, 221 gerçek kabul edilmiş plan.",
       "67 ortam işlemi ve 20 reçetesiz görev bu arşive dahil edilmemiştir.",
       "Ortak beceriler yalnız 00-ortak-beceriler.zip içinde saklanır. Kategori esleme.json dosyası ortak bağımlılıkları gösterir.",
       "Bütün özgün arşivler ve planlar SHA-256 ile doğrulandı. Tüm paketleri ortak bir dizine açarsanız catalog/ ve plans/ birleşir.",
       "Bu kategori arşivleri tek başına çalışan sunucu değildir; çalıştırılabilir Linux paketi ayrı olarak korunur.",
       "", "| Kategori | Benzersiz beceri | Ortak referans | Otomasyon |","|---|---:|---:|---:|"]
for row in summary["categories"]:
    lines.append(f"| {row['category']:02d} — {row['title']} | {row['skills']} | {row['shared_refs']} | {row['automations']} |")
lines += ["",f"Ortak beceriler: {len(common)}. Toplam benzersiz beceri: 346. Toplam plan: 221.",
          "Kabul: 9398/9398 atomik test ve 221/221 Runner kabulü. Bu dışa aktarma kodu veya reçeteyi değiştirmedi."]
(out/"00-OKU.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
print(json.dumps({"categories":17,"unique_skills":len(packed_skills),"plans":len(packed_plans),"shared":len(common)}))
