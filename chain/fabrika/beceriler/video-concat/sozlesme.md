# video-concat 0.1.0
SP03 atomic function. {"width":integer,"height":integer,"fps":integer,"clips":[[string,...],...]} dims1..8 fps1..60 clips1..4 each 0..20 RGB hex frames exact dims, total frames<=40. Return {"width":integer,"height":integer,"fps":integer,"frames":[string,...]} concatenation in given order.
All fields required, no additional fields. Invalid input ValueError; mathematical integer accepted, bool rejected for numbers. Pure deterministic original Python stdlib, no filesystem/network/clock; only user-supplied data.
