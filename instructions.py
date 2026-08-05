import re

from fractions import Fraction


class PeriodicityError(ValueError):
    pass


class Period(list):
    def __invert__(self) -> Fraction:
        return [*self, Fraction()][-1]

    def __neg__(self) -> float:
        self.insert(0, val := self.pop())
        return val

    def __add__(self, other):
        self.append(Fraction(other))

    def equal(self):
        self + abs(-self - -self)

    def less(self):
        self + (~self < ~self) * abs(-self - -self)

    def more(self):
        self + (~self > ~self) * abs(-self - -self)

    def what(self):
        self + ((-self, -self)[1] if -self else -self)

    def no(self):
        self + (0 if -self else 11)

    def sharp(self):
        self + (1 + .5 * (2 <= ~self % 7 < 3 or 6 <= ~self % 7) + -self)

    def flat(self):
        self + (-1 - .5 * (~self % 7 < 1 or 3 <= ~self % 7 < 4) + -self)

    def add(self):
        self + (-self + -self)

    def negate(self):
        self + --self

    def multiply(self):
        self + -self * -self

    def decimal(self):
        self + -self / 10

    def flip(self):
        try:
            self + 1 / -self

        except ZeroDivisionError:
            self + 0

    def zero(self):
        self + 0

    def discard(self):
        -self

    def eleven(self):
        self + 11

    def intermix(self):
        # TODO: Mix up the stack somehow
        pass

    def nine(self):
        self + 9

    def swaps(self):
        a, b, c, d = -self, -self, -self, -self
        self + c, self + d, self + a, self + b

    def output(self) -> str:
        try:
            return chr(int(-self))

        except ValueError:
            return ""

    def quadruple(self):
        self + ~self
        self + ~self
        self + ~self


    INSTRUCTIONS = {
        "≣": equal,
        "«" : less,
        "»": more,
        "⁇": what,
        "‼": no,
        "𝄪": sharp,
        "𝄫": flat,
        "#": add,
        "=": negate,
        "✹": multiply,
        ":": decimal,
        "⫻": flip,
        "8": zero,              # 8 ⭮ oo → 00
        "D": discard,           # DiscarD
        "E": eleven,            # ElEvEn
        "I": intermix,          # IntermIx
        "N": nine,              # NiNe
        "S": swaps,             # SwapS
        "T": output,            # ouTpuT
        "U": quadruple,         # qUadrUple
    }

    @staticmethod
    def decode_int(char: str) -> int:
        if not (match := re.match(r"0x([0-9a-f]+)\1+", code := hex(ord(char)))):
            raise ValueError(f"could not find period in '{char}': {code}")

        else:
            return int(match[1], 16)

    @classmethod
    def validate(cls, program: str):
        for index, char in enumerate([program, program := program + program][0]):
            period = program.index(char, index + 1) - index
            index %= period

            if len({*program[index::period]}) > 1:
                pointer = [" "] * len(program)
                while index < len(pointer):
                    pointer[index] = "^" if program[index] == char else "!"
                    index += period

                raise PeriodicityError(f"{program}...\n                  {''.join(pointer)}")

    def evaluate(self, program: str):
        self.validate(program)

        length = len(program)
        index = 0

        for _ in range(10):
            char = program[index % length]
            if char in self.INSTRUCTIONS:
                if out := self.INSTRUCTIONS[char](self):
                    print(end=out)

            else:
                self + self.decode_int(char)

            index += 1


Period().evaluate("EN✹𝄫T")
