# video-trim 0.1.0
SP03 atomic function. {"width":integer,"height":integer,"fps":integer,"frames":[string,...],"start":integer,"end":integer} dims1..8 fps1..60 frames0..20 exact lowercase packed RGB hex width*height*6 chars, start/end 0..len, start<=end. Return {"width":integer,"height":integer,"fps":integer,"frames":[string,...]} slice [start:end].
All fields required, no additional fields. Invalid input ValueError; mathematical integer accepted, bool rejected for numbers. Pure deterministic original Python stdlib, no filesystem/network/clock; only user-supplied data.
