from collections.abc import Callable
from sys import stdout

from src.easy_cli.style import Color, StyledText, TextStyle, text_width


class FormEntry:
    question: str
    answer_validator: Callable[[str], tuple[bool, str]]
    answer_prefix: str
    answer_style: TextStyle

    def __init__(
        self,
        question: str | StyledText,
        answer_vailidator: Callable[[str], tuple[bool, str]],
        answer_prefix: str = "",
        answer_style: TextStyle | None = None,
    ) -> None:
        self.question = str(question)
        self.answer_validator = answer_vailidator
        self.answer_prefix = answer_prefix
        self.answer_style = answer_style or TextStyle()


class CLI:
    def __init__(self) -> None:
        pass

    def print(self, *components: str | StyledText) -> None:
        text = ""
        for component in components:
            text += str(component)
        print(text)

    def input(self, *prompt: str | StyledText) -> str:
        text = ""
        for component in prompt:
            text += str(component)
        return input(text)

    def grid(self, cells: list[list[str | StyledText]], placeholder: str = "") -> None:
        if len(cells) == 0:
            return

        rows: list[str] = []

        row_count = len(cells[0])
        for column in cells:
            if row_count != len(column):
                raise ValueError("All columns must have the same number of rows.")
            rows.append("")

        for i, column in enumerate(cells):
            row_width = 0

            for i, row in enumerate(column):
                width = text_width(row)
                row_width = max(row_width, width)
                rows[i] += str(row)

            for i, _ in enumerate(rows):
                rows[i] += " " * (row_width - text_width(column[i]))

            if i < len(cells) - 1:
                rows[i] += placeholder

        for row in rows:
            print(row)

    def form(self, *entries: FormEntry) -> list[str]:
        question_width: int = 0

        for entry in entries:
            question_width = max(question_width, text_width(entry.question))

        answers: list[str] = []

        for entry in entries:
            has_failed = False
            while True:
                question: str = (
                    entry.question
                    + " " * (question_width - text_width(entry.question))
                    + entry.answer_prefix
                    + str(entry.answer_style)
                )
                answer = input(question)
                _ = stdout.write("\033[0m")
                valid, error = entry.answer_validator(answer)
                if valid:
                    answers += answer
                    if has_failed:
                        _ = stdout.write("\033[2A\033[2M\r")
                        print(question + answer + "\033[0m")

                    break
                else:
                    if not has_failed:
                        _ = stdout.write("\033[1A\033[1M\r")
                        has_failed = True
                    else:
                        _ = stdout.write("\033[2A\033[2M\r")
                    print(StyledText(error).text_color(Color.RED))

        return answers
