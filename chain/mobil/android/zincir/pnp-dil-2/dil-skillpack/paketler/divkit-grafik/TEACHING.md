# İş kuralı

Kural sürümü `0.1.0`.

SVG metni dokunulmadan UTF-8 baytlarına, oradan dolgulu standart base64'e çevrilir ve data URI olarak görsel öğesine konur. Görselin en-boy oranı çizim boyutundan, kesin kesirle 4 ondalığa yarım yukarı yuvarlanarak gelir. Altına güven etiketinin sabit metni yazılır; kartın geri kalanı sabittir.

İlk örnek `ornek`. Diğer sınırlar ve beklenen sonuçlar [tests/vectors.json](tests/vectors.json) içinde vektör kimlikleriyle kayıtlı.
