# Aşağıdaki tanımlar https://github.com/pimutils/khal commit b467fc89840acba578f86a532208415ad1207404 (v0.13.0)
# dosyalarından satır satır, değiştirilmeden kopyalanmıştır. Yalnız en alttaki perform bu pakete aittir.
# ---- khal/terminal.py satır 25
from typing import NamedTuple, Optional
# ---- khal/terminal.py satır 28-30
class NamedColor(NamedTuple):
    color_index: int
    light: bool
# ---- khal/terminal.py satır 36-54
RESET = '\33[0m'
COLORS: dict[str, NamedColor] = {
    'black': NamedColor(color_index=0, light=False),
    'dark red': NamedColor(color_index=1, light=False),
    'dark green': NamedColor(color_index=2, light=False),
    'brown': NamedColor(color_index=3, light=False),
    'dark blue': NamedColor(color_index=4, light=False),
    'dark magenta': NamedColor(color_index=5, light=False),
    'dark cyan': NamedColor(color_index=6, light=False),
    'white': NamedColor(color_index=7, light=False),
    'light gray': NamedColor(color_index=7, light=True),
    'dark gray': NamedColor(color_index=0, light=True),  # actually light black
    'light red': NamedColor(color_index=1, light=True),
    'light green': NamedColor(color_index=2, light=True),
    'yellow': NamedColor(color_index=3, light=True),
    'light blue': NamedColor(color_index=4, light=True),
    'light magenta': NamedColor(color_index=5, light=True),
    'light cyan': NamedColor(color_index=6, light=True)
}
# ---- khal/terminal.py satır 57-118
def get_color(
    fg: Optional[str]=None,
    bg: Optional[str]=None,
    bold_for_light_color: bool=False,
) -> str:
    """convert foreground and/or background color in ANSI color codes

    colors can be a color name from the ANSI color palette (e.g. 'dark green'),
    a number between 0 and 255 (still pass them as a string) or an HTML color in
    the style `#00FF00` or `#ABC`

    :param fg: foreground color
    :param bg: background color
    :returns: ANSI color code
    """

    result = ''
    for colorstring, is_bg in ((fg, False), (bg, True)):
        if colorstring:
            color = '\33['
            if colorstring in COLORS:
                # 16 color palette
                if not is_bg:
                    # foreground color
                    c = 30 + COLORS[colorstring].color_index
                    if COLORS[colorstring].light:
                        if bold_for_light_color:
                            color += '1;'
                        else:
                            c += 60
                else:
                    # background color
                    c = 40 + COLORS[colorstring].color_index
                    if COLORS[colorstring].light:
                        if not bold_for_light_color:
                            c += 60
                color += str(c)
            elif colorstring.isdigit():
                # 256 color palette
                if not is_bg:
                    color += '38;5;' + colorstring
                else:
                    color += '48;5;' + colorstring
            else:
                # HTML-style 24-bit color
                if len(colorstring) == 4:
                    # e.g. #ABC, equivalent to #AABBCC
                    r = int(colorstring[1] * 2, 16)
                    g = int(colorstring[2] * 2, 16)
                    b = int(colorstring[3] * 2, 16)
                else:
                    # e.g. #AABBCC
                    r = int(colorstring[1:3], 16)
                    g = int(colorstring[3:5], 16)
                    b = int(colorstring[5:7], 16)
                if not is_bg:
                    color += f'38;2;{r!s};{g!s};{b!s}'
                else:
                    color += f'48;2;{r!s};{g!s};{b!s}'
            color += 'm'
            result += color
    return result
# ---- khal/terminal.py satır 121-137
def colored(
    string: str,
    fg: Optional[str]=None,
    bg: Optional[str]=None,
    bold_for_light_color: bool=True,
) -> str:
    """colorize `string` with ANSI color codes

     see get_color for description of `fg`, `bg` and `bold_for_light_color`
    :param string: string to be colorized
    :returns: colorized string
    """
    result = get_color(fg, bg, bold_for_light_color)
    result += string
    if fg or bg:
        result += RESET
    return result


def perform(girdi):
    islev = colored
    return islev(**girdi)
