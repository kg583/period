from instructions import *


PERIODIC_CHARS = "".join(chr(c)
                         for n in range(1, 257)
                         for i in [2, 3, 5]
                         if (c := int(f"{n:x}" * i, 16)) < 0x110000
                         and chr(c) not in Period.INSTRUCTIONS
                         ).encode("utf8", "replace").decode().replace("?", "")

print(PERIODIC_CHARS)
