# image-format-convert 0.1.0
SP03 atomic function. {"width":integer,"height":integer,"rgb_hex":string,"format":string} dims1..32, exact lowercase packed RGB hex, format ppm or pgm. Return {"image_hex":string} P6 header ASCII "P6\nW H\n255\n" + RGB bytes for ppm; P5 analogous header plus one grayscale byte per pixel (77R+150G+29B+128)//256. Output lowercase hex.
All stated fields required, no extra fields. Invalid input ValueError; mathematical JSON integers accepted, booleans rejected for numeric fields. Original deterministic Python stdlib, no filesystem/network/clock.
