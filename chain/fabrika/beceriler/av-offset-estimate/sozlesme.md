# av-offset-estimate 0.1.0
SP03 atomic function. {"audio_ms":integer,"video_ms":integer} each 0..1000000000. Return {"offset_ms":integer} video_ms-audio_ms so adding to audio aligns markers.
All stated fields required, no additional fields including nested records. Invalid input raises ValueError. Mathematical JSON integers accepted, boolean rejected in numeric fields. Original pure deterministic Python standard library implementation, no network/filesystem/clock; only supplied data.
