from enum import Enum
from typing import override

from src.easy_cli.util import string_width


class Format(Enum):
    BOLD = 1
    UNDERLINE = 4
    SLOW_BLINK = 5
    RAPID_BLINK = 6
    REVERSE_VIDEO = 7


class Color(Enum):
    BLACK = 30
    RED = 31
    GREEN = 32
    YELLOW = 33
    BLUE = 34
    MAGENTA = 35
    CYAN = 36
    WHITE = 37
    BRIGHT_BLACK = 90
    BRIGHT_RED = 91
    BRIGHT_GREEN = 92
    BRIGHT_YELLOW = 93
    BRIGHT_BLUE = 94
    BRIGHT_MAGENTA = 95
    BRIGHT_CYAN = 96
    BRIGHT_WHITE = 97


def background_color_code(color: Color) -> int:
    return color.value + 10


def text_width(text: str | StyledText) -> int:
    if isinstance(text, StyledText):
        return text.width()
    else:
        return string_width(text)


class TextStyle:
    formats: list[Format]
    fg_color: Color | None
    bg_color: Color | None

    def __init__(
        self,
        text_color: Color | None = None,
        background_color: Color | None = None,
        styles: list[Format] | None = None,
    ) -> None:
        self.formats = styles or []
        self.fg_color = text_color
        self.bg_color = background_color

    def add_format(self, format: Format) -> TextStyle:
        self.formats.append(format)
        return self

    def text_color(self, color: Color) -> TextStyle:
        self.fg_color = color
        return self

    def background_color(self, color: Color) -> TextStyle:
        self.bg_color = color
        return self

    def is_empty(self) -> bool:
        return (
            len(self.formats) == 0 and self.fg_color == None and self.bg_color == None
        )

    @override
    def __str__(self) -> str:
        if self.is_empty():
            return ""

        ansi = "\033["

        for style in self.formats:
            ansi += str(style.value)
            ansi += ";"

        if self.fg_color is not None:
            ansi += str(self.fg_color.value)
            ansi += ";"

        if self.bg_color is not None:
            ansi += str(background_color_code(self.bg_color))
            ansi += ";"

        return ansi[:-1] + "m"


class StyledText:
    text: str
    style: TextStyle

    def __init__(self, text: str, style: TextStyle | None = None) -> None:
        self.text = text
        self.style = style or TextStyle()

    def add_format(self, format: Format) -> StyledText:
        _ = self.style.add_format(format)
        return self

    def text_color(self, color: Color) -> StyledText:
        _ = self.style.text_color(color)
        return self

    def background_color(self, color: Color) -> StyledText:
        _ = self.style.background_color(color)
        return self

    def width(self) -> int:
        return string_width(self.text)

    @override
    def __str__(self) -> str:
        if self.style.is_empty():
            return self.text
        else:
            return str(self.style) + self.text + "\033[0m"
