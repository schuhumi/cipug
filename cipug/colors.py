import os
import sys


def color_supported() -> bool:
    """Return True if ANSI color escape codes should be emitted.

    Color is disabled when any of the following applies:
    - NO_COLOR environment variable is set to a non-empty, non-"0" value
      (https://no-color.org)
    - TERM is "dumb" (no terminal support)
    - Neither stdout nor stderr is a terminal (e.g. output is piped,
      redirected, or captured by another program)

    FORCE_COLOR overrides everything and forces color on.
    """
    if os.environ.get("FORCE_COLOR", "0") not in ("", "0"):
        return True
    if os.environ.get("NO_COLOR", "0") not in ("", "0"):
        return False
    if os.environ.get("TERM") == "dumb":
        return False
    return sys.stdout.isatty() or sys.stderr.isatty()


_color_enabled = color_supported()


def _e(code: str) -> str:
    """Return the escape code, or an empty string if color is disabled."""
    return code if _color_enabled else ""


class colors:
    # Escape sequences for colorful text in the terminal. They are empty
    # strings unless color output is supported (see color_supported()),
    # so piping or capturing output never contains raw escape codes.
    Reset = _e("\033[0m")

    Bold       = _e("\033[1m")
    Dim        = _e("\033[2m")
    Underlined = _e("\033[4m")
    Blink      = _e("\033[5m")
    Reverse    = _e("\033[7m")
    Hidden     = _e("\033[8m")

    ResetBold       = _e("\033[21m")
    ResetDim        = _e("\033[22m")
    ResetUnderlined = _e("\033[24m")
    ResetBlink      = _e("\033[25m")
    ResetReverse    = _e("\033[27m")
    ResetHidden     = _e("\033[28m")

    Default      = _e("\033[39m")
    Black        = _e("\033[30m")
    Red          = _e("\033[31m")
    Green        = _e("\033[32m")
    Yellow       = _e("\033[33m")
    Blue         = _e("\033[34m")
    Magenta      = _e("\033[35m")
    Cyan         = _e("\033[36m")
    LightGray    = _e("\033[37m")
    DarkGray     = _e("\033[90m")
    LightRed     = _e("\033[91m")
    LightGreen   = _e("\033[92m")
    LightYellow  = _e("\033[93m")
    LightBlue    = _e("\033[94m")
    LightMagenta = _e("\033[95m")
    LightCyan    = _e("\033[96m")
    White        = _e("\033[97m")

    BackgroundDefault      = _e("\033[49m")
    BackgroundBlack        = _e("\033[40m")
    BackgroundRed          = _e("\033[41m")
    BackgroundGreen        = _e("\033[42m")
    BackgroundYellow       = _e("\033[43m")
    BackgroundBlue         = _e("\033[44m")
    BackgroundMagenta      = _e("\033[45m")
    BackgroundCyan         = _e("\033[46m")
    BackgroundLightGray    = _e("\033[47m")
    BackgroundDarkGray     = _e("\033[100m")
    BackgroundLightRed     = _e("\033[101m")
    BackgroundLightGreen   = _e("\033[102m")
    BackgroundLightYellow  = _e("\033[103m")
    BackgroundLightBlue    = _e("\033[104m")
    BackgroundLightMagenta = _e("\033[105m")
    BackgroundLightCyan    = _e("\033[106m")
    BackgroundWhite        = _e("\033[107m")