# vp8-packetize 0.1.0

Kodlanmış tek bir VP8 görüntü karesini RTP yüklerine böler ve her yükün başına VP8 tanımlayıcısını (RFC 7741) koyar. Görüntülü görüşmenin "kareyi pakete sığdır" adımıdır; kameraya ya da ağa erişmez.

Girdi: `frame_base64` (1..30000 baytlık VP8 karesi), `picture_id` (0..32767) ve `max_payload_size` (200..1200 bayt, tanımlayıcı dahil).

Her yük 4 baytlık tanımlayıcı ve kare parçasıdır; ilk yükte başlangıç biti açıktır, bütün yükler aynı `picture_id` değerini taşır. Parçalar sırayla birleştirilince özgün kare bayt bayt geri gelir.

Çıktı: `payloads_base64`, `keyframe` (kare tek başına çözülebilir mi: anahtar kare biti ve 9D 01 2A başlangıç kodu), `next_picture_id` (32767'den sonra 0), `marker` (`last`) ve `timestamp_step` (0).

Karenin görüntü içeriği çözülmez ve doğrulanmaz; VP8 olmayan baytlar da bölünür, bu durumda `keyframe` çoğunlukla false olur.
