# rtp-packetize 0.1.0

Kodlanmış ses ya da görüntü yüklerini ardışık RTP paketlerine sarar. Sesli ve görüntülü görüşmenin ortak "paketle" adımıdır; paketleri ağa göndermez.

Girdi: `payloads_base64` (1..256 yük, her biri 1..1200 bayt), `payload_type` (0..127; RTCP ile karışan 72..76 geçersiz), `sequence_number` (0..65535), `timestamp` ve `ssrc` (0..4294967295), `timestamp_step` (0..960000) ve `marker` (`first`, `last`, `none`).

Her paket 12 baytlık başlık (sürüm 2; dolgu, uzantı ve CSRC yok) ve yükten oluşur. i. paketin sırası `sequence_number + i` (mod 2^16), zamanı `timestamp + i × timestamp_step` (mod 2^32). Seste adım çerçeve uzunluğudur; bir görüntü karesinin bütün paketleri aynı zamanı taşır, adım 0'dır. `marker` işaret bitinin hangi pakete konacağını söyler.

Çıktı: `packets_base64`, `packet_count` ve sonraki çağrıda kullanılacak `next_sequence_number`.

Paketler şifresizdir; WebRTC ya da SRTP kullanan sistemler bu paketleri göndermeden önce ayrıca şifreler.
