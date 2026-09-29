from instructions import *


PERIODIC_CHARS = "".join(chr(c)
                         for n in range(1, 257)
                         for i in [2, 3, 5]
                         if (c := int(f"{n:x}" * i, 16)) < 0x110000
                         and chr(c) not in Period.INSTRUCTIONS
                         ).encode("utf8", "replace").decode().replace("?", "")


def get_periods(program: str) -> dict:
    periods = {}
    for char in program:
        if program.count(char) < 2:
            program += char

        start = program.index(char)
        period = program.index(char, start + 1) % (len(program) + 1) - start
        periods[char] = (Period.decode(char), start, period)

        if char in program[start::period].lstrip(char):
            raise ValueError(
                f"char '{char}' does not appear periodically on a prefix of [{start}::{period}]: {program[start::period]}")

    return periods
