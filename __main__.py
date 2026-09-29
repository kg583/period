from instructions import *


def evaluate(program: str, *, input: str = "", debug: int = 0, iterations: int = None):
    periods = {}
    for char in program:
        if program.count(char) < 2:
            program += char

        start = program.index(char)
        period = program.index(char, start + 1) % (len(program) + 1) - start
        periods[char] = (Period.decode(char), start, period)

        if char in program[start::period].lstrip(char):
            raise ValueError(f"char '{char}' does not appear periodically on a prefix of [{start}::{period}]: {program[start::period]}")

    index = 0
    multiverse = [Period(input + "\x00")]

    while 0 < len(multiverse) <= 9_192_631_770 and (iterations is None or index < iterations):
        instrs = [instr for instr, start, period in periods.values() if index >= start and (index - start) % period == 0] or [None]
        if debug and index % debug == 0:
            print(f"\n---- {index:08} ----")
            print(f"Instrs: {' '.join('.%s' % (instr if isinstance(instr, int) or instr is None else instr.__name__) for instr in instrs)}")

        future = []

        for number, timeline in enumerate(multiverse):
            if debug and index % debug == 0:
                print(f"Branch #{number + 1}: [{' '.join(map(str, timeline.stack[::-1]))} ... ]")

            for instr in instrs:
                try:
                    branch = +timeline
                    branch.evaluate(instr)
                    future.append(branch)

                except:
                    pass

        index += 1
        multiverse = future


def run_sample(name: str, *, input: str = "", debug: int = 0, iterations: int = None):
    with open(f"samples/{name}.period", encoding="utf8") as file:
        evaluate(file.read().strip(), input=input, debug=debug, iterations=iterations)


if __name__ == "__main__":
    run_sample("hello-world")
