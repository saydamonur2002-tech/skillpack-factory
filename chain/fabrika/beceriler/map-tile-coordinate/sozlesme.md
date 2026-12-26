# map-tile-coordinate 0.1.0
SP03 atomic function. {"zoom":integer,"x":integer,"y":integer} zoom 0..22, x,y >=0 <2^zoom. Return {"quadkey":string} for bits from zoom-1 down to 0 append xbit+2*ybit as digit; zoom=0 empty. No bool.
All fields required, no additional fields (including nested records). Inputs must follow stated constraints; invalid input raises ValueError; mathematical JSON integers accepted, booleans rejected for integer fields. Pure deterministic original Python stdlib implementation, no network, filesystem, clock, external dependency.
