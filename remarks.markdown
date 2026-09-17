# `.`

"." (rendered as "period" in situations where its actual name would be inconvenient, ambiguous, or disallowed) is an obfuscated language all about periodicity.
- **Programs?** Periodic by construction.
- **Instructions?** Named with (somewhat) periodic mnemonics.
- **Stacks?** Believe it or not, also periodic.

### Programs

Programs are infinite, eventually periodic sequences of overlapping instructions represented by single Unicode characters. Execution proceeds in discrete timesteps, represented below going from left to right indefinitely. Such infinite programs are specified finitely in *comPact Periodic Program* notation (PPP), whose parsing proceeds as follows:

1. Characters which appear only once are appended to the end in the order they appear.
2. Each character's first appearance determines its starting position, and the span until its second appearance sets its period. 

Overlapping periods are permitted and lead to program superposition (see below). Future appearances of a character *must* follow its established period *exactly* for some number of repetitions, without holes or gaps.

Some examples:
```
ABC => ABCABC => A  A  A  A   ...
                  B  B  B  B
                   C  C  C  C
            
ABACABA => A A A A A A A A  ...
            B   B   B   B
              C   C   C   C
            
AABCDCBD => AAAAAAAAAAAAAA    ...
              B   B   B   B
               C C C C C C C
                D  D  D  D  D
                
AABCDCDBDB => invalid (B is not periodic)
AABCDCDBDC => invalid (C is not exactly periodic)
            
FALAFEL => FALAFELE => F   F   F   F    ...
                        A A A A A A A
                         L   L   L   L
                          E E E E E E
```

Multiple characters appearing at the same timestep are in superposition and cause program execution to branch into separate timelines for each character. Each timeline proceeds independently until crashing, with the program terminating completely only when all timelines have ended.

To standardize the consequences of runaway multiversal explosion, which could vary greatly between machines and implementations, the entire program will crash in the event more than 9,192,631,770 timelines concurrently exist.

### Stacks

All stack elements are real numbers with eventually periodic decimal expansion. The stack itself is periodic: pushing increases the period, while popping simply cycles it; peeking or popping from the empty stack is a runtime error.

A sample stack evolution:
1. `x -> [] = [x x ...]`
2. `y -> [x] = [y x y x ...]`
3. `y <- [y, x] = [x y x y ...]`
4. `x <- [x, y] = [y x y x ...]`
5. `z -> [y, x] = [z y x z y x ...]`
6. `z <- [z, y, x] = [y x z y x z ...]`

Stacks are completely independent across timelines.

### Instructions

Instructions operate on the top of the stack `[a b c ... ]`, popping however many elements their action requires. All numbers beside `0` are truthy.

| __Instruction__    | __Action__                             | __Instruction__     | __Action__                            |
|--------------------|----------------------------------------|---------------------|---------------------------------------|
| `8` (zero)         | Push `0`                               | `𝄪` (double sharp) | Push `a` incremented by two semitones |
| `D` (DiscarD)      | Pop                                    | `𝄫` (double flat)  | Push `a` decremented by two semitones |
| `E` (ElEvEn)       | Push `11`                              | `#` (add)           | Push `a + b`                          |
| `G` (GooGol)       | Push `10 ** 100`                       | `=` (subtract)      | Push `a - b`                          |
| `I` (IntermIx)     | Randomly shuffle the stack             | `≡` (negate)        | Push `-a`                             |
| `N` (NiNe)         | Push `9`                               | `✹` (multiply)      | Push `a * b`                          |
| `R` (RiveR)        | Push a character from the input stream | `⫽` (divide)        | Push `a / b`                          |
| `S` (SwapS)        | Push `b`; push `a`                     | `:` (decimal)       | Push `a / 10`                         |
| `T` (ouTpuT)       | Print `a`                              | `⫻` (flip)          | Push `1 / a`                          |
| `"` (double quote) | Print `chr(floor(a))`                  | `∥` (divides)       | Push `a % b ? 0 : 11`                 |
| `U` (qUadrUple)    | Push `a` four times                    | `∬` (integrate)     | Push `(a ** (b + 1)) / (b + 1)`       |
|                    |                                        | `≣` (equal)         | Push `abs(a - b)`                     |
|                    |                                        | `≪` (less than)     | Push `max(b - a, 0)`                  | 
|                    |                                        | `≫` (greater than)  | Push `min(a - b, 0)`                  |
|                    |                                        | `⁇` (what)          | Push `a ? b : c`                      |
|                    |                                        | `‼` (no)            | Push `a ? 0 : 11`                     |

Any character appearing in a program not in the above table is a character literal. At compile time, its Unicode codepoint value is represented in hexadecimal. The (longest) period in its representation is interpreted as a decimal number; the character literal is then an instruction to push this value to the stack. If there is no repeated period, an error is raised at compile time. Characters from the input stream are, meanwhile, pushed without this decoding step.

Runtime errors occur in the situations you'd expect (e.g. dividing by zero, printing an illegal character, exhausting input, etc.). Have fun!
