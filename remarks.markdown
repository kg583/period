# `.`

"." (rendered as "period" in situations where its actual name would be inconvenient, ambiguous, or disallowed) is an obfuscated language all about periodicity.
- **Programs?** Periodic by construction.
- **Instructions?** Named with (somewhat) periodic mnemonics.
- **Stacks?** Believe it or not, also periodic.

This submission was designed with three goals in mind:
1. Lots of jokes to do with periodicity
2. Code that is nearly impossible to read *and* write
3. A language that is nonetheless computationally interesting

### Programs

Programs are infinite, eventually periodic sequences of overlapping instructions represented by single Unicode characters. Execution proceeds in discrete timesteps, represented below going from left to right indefinitely. Such infinite programs are specified finitely in *comPact Periodic Program* notation (PPP), whose parsing proceeds as follows:

1. Characters which appear only once are appended to the end in the order they appear.
2. Each character's first appearance determines its starting position, and the span until its second appearance sets its period. 

Overlapping periods are permitted and lead to program superposition (see below). Future appearances of a character *must* follow its established period *exactly* for some number of repetitions, without holes or gaps.

Note that it is possible for positions in the full period of a program to contain no instruction after the elaboration described above; these are simply no-ops (see `polygraph.period`).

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

To standardize the consequences of runaway multiversal explosion, which could vary greatly between machines and implementations, the entire program will crash in the event more than 9,192,631,770 timelines concurrently exist. Execution order of branches themselves is, meanwhile, *not* standardized and should not be relied upon.

### Stacks

All stack elements are real numbers with eventually periodic decimal expansion. The stack itself is periodic, with four operations to manipulate it.
- Push: Put a value at the top, increasing the period
- Pop: Put the topmost value at the bottom, cycling the period
- Unpop: Put the bottommost value at the top, cycling the period in the other direction
- Discard: Remove the topmost value, decreasing the period

In this way, repeatedly popping from a stack will yield the starting stack contents in a loop. Popping, unpopping, or discarding from the empty stack is a runtime error.

A sample stack evolution, with `...` denoting the apparent period:
1. `Push x to [] = [x x ...]`
2. `Push y to [x] = [y x y x ...]`
3. `Pop from [y, x] = [x y x y ...]`
4. `Unpop from [x, y] = [y x y x ...]`
5. `Discard from [y, x] = [x x ...]`

Stacks are completely independent across timelines. At program start, the stack is `[1 ... ]`.

### Instructions

Instructions operate on the top of the stack `[a b c ... ]`, collecting and discarding however many elements their action requires once before computation. All numbers beside `0` are truthy.

| __Instruction__    | __Action__                      | __Instruction__     | __Action__                             |
|--------------------|---------------------------------|---------------------|----------------------------------------|
| `8` (zero)         | Push `0`                        | `𝄪` (double sharp) | Push `a` incremented by two semitones* |
| `D` (DiscarD)      | Discard                         | `𝄫` (double flat)  | Push `a` decremented by two semitones* |
| `E` (ElEvEn)       | Push `11`                       | `#` (add)           | Push `a + b`                           |
| `G` (GooGol)       | Push `10 ** 100`                | `=` (subtract)      | Push `a - b`                           |
| `I` (IntermIx)     | Randomly shuffle the stack      | `≡` (negate)        | Push `-a`                              |
| `N` (NiNe)         | Push `9`                        | `✹` (multiply)      | Push `a * b`                           |
| `P` (PoP)          | Pop                             | `⫽` (divide)        | Push `a / b`                           |
| `R` (RiveR)        | Push a character from the river | `:` (decimal)       | Push `a / 10`                          |
| `S` (SwapS)        | Push `a`; push `b`              | `⫻` (flip)          | Push `1 / a`                           |
| `T` (ouTpuT)       | Print `a`                       | `∥` (divides)       | Push `b % a ? 0 : 11`                  |
| `"` (double quote) | Print `chr(floor(a))`           | `∬` (integrate)     | Push `(a ** (b + 1)) / (b + 1)`        |
| `U` (qUadrUple)    | Push `a` four times             | `≣` (equal)         | Push `abs(a - b)`                      |
| `⁇` (maybe)        | Peek; if `0`, discard           | `≪` (less than)     | Push `max(b - a, 0)`                   | 
| `‼` (unpop)        | Unpop                           | `≫` (greater than)  | Push `max(a - b, 0)`                   |
*The integers are the notes of the C major scale, with middle C at `0`

Any character appearing in a program not in the above table is a character literal. At compile time, its Unicode codepoint value is represented in hexadecimal. The (longest) period in its representation is interpreted as a decimal number; the character literal is then an instruction to push this value to the stack. If there is no repeated period, an error is raised at compile time. Characters from the input stream are, meanwhile, pushed without this decoding step.

Runtime errors occur in the situations you'd expect (e.g. dividing by zero, printing an illegal character, exhausting input, etc.).

### Input

The input stream, called the *river*, repeats indefinitely, with a null byte between each period. For example, the program `R"` on input `Test` prints `Test\0Test\0...` forever.

### Writing .

The periodicity of everything to do with execution requires one to solve at least one of the following problems when attempting to write a program in .:
- Carefully complete some finite execution within a single full period and then crash (see `hello_world.period`).
  - This often involves "dummy operations" to pad certain key operations onto a usable period.
- Arrange commands to line up across multiple periods, and then maybe crash (see `echo.period`).
  - Initialization is extremely challenging in this case; the nonemptiness of the initial stack is a small crutch to enable any nontrivial progress in this department.
- Invoke superposition to achieve conditional execution (really hard).
  - Superposition is, generally, more of an obstacle to program writing than an execution tool (which is partly the point), but I would love to be proven wrong!
- Get really lucky.

### Computational Complexity

The computational complexity of . is a difficult matter to prove. The most natural Turing tarpit target is the [Bitwise Cyclic Tag](https://esolangs.org/wiki/Bitwise_Cyclic_Tag) (or some variant thereof), where we'll use the river to store the program as `\0` or `\1` chars and indefinitely emulate each command from it. Each period ends in `\0` by necessity, but this is trivial to work around if we have arbitrary emultation.

Indeed, we can achieve the effect of the `10` and `11` commands (`0` and `1` in CT) without too much trouble; the following snippet (which contains no repeated instructions) operates on the data string for a BCT program stored on the stack in reverse order, discarding the most recent bit of input from the river if and only if the bottom of the stack is `1`.
```
R‼∬⁇8𝄪∥ª≫:P
[_ z y ... b 1] -> [1 _ z y ... b 1] -> [1 1 _ z y ... b] -> [1/2 _ z y ... b] -> [1/2 _ z y ... b] -> [0 1/2 _ z y ... b] -> [1 1/2 _ z y ... b] -> [0 _ z y ... b] -> [10 0 _ z y ... b] -> [10 _ z y ... b] -> [1 _ z y ... b] -> [_ z y ... b 1]
[_ z y ... b 0] -> [1 _ z y ... b 0] -> [0 1 _ z y ... b] -> [0 _ z y ... b]   -> [_ z y ... b]     -> [0 _ z y ... b]     -> [1 _ z y ... b]     -> [11 z y ... b]  -> [10 11 z y ... b]  -> [0 z y ... b]    -> [0 z y ... b]   -> [z y ... b 0]
```

Alas, the `0` command (`;` in CT) proves cumbersome. Perhaps there is some superposition chicanery that can pull it off, but I could not find it. By replacing `P` with `⁇` in the above snippet, and padding the front with two dummy operations like `ED` to make the `⁇` period work, we can achieve *nearly* the same effect, where now `10` and `11` are composite instructions which conditionally extend the data stream *and* clip off the front of it.

I call this BCT variant "Weave Tag"; running `weave-tag.period` with `debug=14` and an input program of your choice to see the stack after each full period should give a sense as to why. It *might* be Turing-complete, in the same sort of way that [Grill Tag](https://esolangs.org/wiki/Grill_Tag) is, but a proof would be too great for the margins of this contest's length to contain. It's cute, though, whatever it is; run-length encoding the stack shows it also has a sort-of string rewriting flavor.

However, it turns out our snippet is nearly all the way to another tarpit: [Echo Tag](https://esolangs.org/wiki/Echo_Tag). Replacing `P` with `D`, we obtain complete emulation of 1-Echo Tag programs (stored again in the river as `\0` or `\1` chars). However, 1-Echo Tags can't actually do anything (the data string never grows!), so we need to pivot slightly. To emulate *n*-Echo Tags, we'll keep the snippet as-is and instead duplicate each character in the river *n* times. But now we've lost the unconditional dequeue from the data string, and can't easily insert it due to periodicity...

...unless *n* = 2, wherein we can just alternate between popping and discarding. Unfortunately, 2-Echo Tags are not yet proven Turing complete (though they probably are; see [TPIMI](https://esolangs.org/wiki/The_Program_Is_Mostly_Ignored)). The smallest *n* for which Turing completeness *is* known is *n* = 68, arising from a [small universal Turing machine](https://esolangs.org/wiki/UT19). Encoding the machine into the format required for our system of emulating 68-Echo Tags (if we could pull off the discarding) is left as an exercise for the reader.