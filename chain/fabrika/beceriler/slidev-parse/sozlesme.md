# slidev-parse sözleşmesi

Görev: Slidev sunum Markdown metnini Slidev'in kendi ayrıştırıcısıyla slaytlara ayırmak (https://github.com/slidevjs/slidev commit d6246eaf5087668cffa4756c9efa723a64fe4e96, `packages/parser/src/core.ts`, `parseSync`). Kaynak JavaScript olarak, değişmeden, ayrı bağımlılıktan çalışır. Girdi `markdown`; sonuç ayrıştırıcının nesnesi. Örnekler yalnız kaynağın `test/parser.test.ts` dosyasındandır.
