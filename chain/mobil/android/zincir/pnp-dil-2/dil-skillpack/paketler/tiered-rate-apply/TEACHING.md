# İş kuralı

Kural sürümü `0.1.0`.

Kademe tablosundaki `up_to` birikimli üst sınırdır. Miktar ardışık bloklara bölünür; her bloğa düşen miktar yalnız o bloğun fiyatıyla çarpılır ve çarpımlar toplanır. Tutar kesin kesirle hesaplanır, en sonda bir kez yarımda sıfırdan uzağa yuvarlanır. Sınırdaki miktar alttaki kademeye aittir; tutar sınırda süreklidir. Eksi miktar ya da kesin artmayan sınırlar bütün girdiyi reddeder.

İlk örnek `increasing-block`. Diğer sınırlar ve beklenen sonuçlar [tests/vectors.json](tests/vectors.json) içinde vektör kimlikleriyle kayıtlı.
