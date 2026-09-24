import re

from dataclasses import dataclass, field
from fractions import Fraction
from math import floor
from random import shuffle


@dataclass
class Period:
    input: list
    stack: list = field(default_factory=lambda: [])

    def __invert__(self) -> Fraction:
        return self.stack[-1]

    def __neg__(self) -> Fraction:
        self.stack.insert(0, val := self.stack.pop())
        return val

    def __pos__(self) -> 'Period':
        return Period(self.input.copy(), self.stack.copy())

    def __add__(self, other):
        self.stack.append(Fraction(other))

    def zero(self):
        self + 0

    def discard(self):
        self.stack.pop()

    def eleven(self):
        self + 11

    def googol(self):
        self + 10 ** 100

    def intermix(self):
        shuffle(self.stack)

    def nine(self):
        self + 9

    def pop(self):
        -self

    def river(self):
        self + ord(self.input.pop(0))

    def swaps(self):
        a, b, c, d = -self, -self, -self, -self
        self + c, self + d, self + a, self + b

    def output(self) -> str:
        return str(-self)

    def quote(self):
        return chr(floor(-self))

    def quadruple(self):
        self + ~self
        self + ~self
        self + ~self

    def maybe(self):
        if val := -self:
            self + val

    def no(self):
        self + (0 if -self else 11)

    def sharp(self):
        self + (1 + .5 * (2 <= ~self % 7 < 3 or 6 <= ~self % 7) + -self)

    def flat(self):
        self + (-1 - .5 * (~self % 7 < 1 or 3 <= ~self % 7 < 4) + -self)

    def add(self):
        self + (-self + -self)

    def subtract(self):
        self + (-self - -self)

    def negate(self):
        self + --self

    def multiply(self):
        self + -self * -self

    def decimal(self):
        self + -self / 10

    def divide(self):
        self + -self / -self

    def flip(self):
        self + 1 / -self

    def divides(self):
        self + -self % -self
        self.no()

    def integrate(self):
        self + (-self) ** (b := -self + 1) / b

    def equal(self):
        self + abs(-self - -self)

    def less(self):
        self + -min(-self - -self, Fraction())

    def more(self):
        self + min(-self - -self, Fraction())


    INSTRUCTIONS = {
        '8': zero,          # 8 ⭮ oo → 00
        'D': discard,       # DiscarD
        'E': eleven,        # ElEvEn
        'G': googol,        # GooGol
        'I': intermix,      # IntermIx
        'N': nine,          # NiNe
        'P': pop,           # PoP
        'R': river,         # RiveR
        'S': swaps,         # SwapS
        'T': output,        # ouTpuT
        '"': quote,         # "a"
        'U': quadruple,     # qUadrUple
        '⁇': maybe,
        '‼': no,
        '𝄪': sharp,
        '𝄫': flat,
        '#': add,
        '=': subtract,
        '≡': negate,
        '✹': multiply,
        '⫽': divide,
        ':': decimal,
        '⫻': flip,
        '∥': divides,
        '∬': integrate,
        '≣': equal,
        '≪': less,
        '≫': more
    }

    @classmethod
    def decode(cls, char: str):
        if char in cls.INSTRUCTIONS:
            return cls.INSTRUCTIONS[char]

        elif not (match := re.fullmatch(r"0x([0-9a-f]+)\1+", code := hex(ord(char)))):
            raise ValueError(f"could not find period in '{char}': {code}")

        else:
            return int(match[1], 16)

    def evaluate(self, instr):
        if isinstance(instr, int):
            self + instr

        else:
            if out := instr(self):
                print(end=out)

__all__ = ["Period"]
