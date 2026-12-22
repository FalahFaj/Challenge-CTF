from math import prod
from pathlib import Path


lines = Path(__file__).with_name("mancing.txt").read_text().splitlines()
a_digits = lines[7][3:44:4] + lines[8][40:3:-4] + lines[9][1:42:4]
b_digits = lines[10][42:1:-4] + lines[11][3:16:4]
assert len(a_digits) == 32 and len(b_digits) == 15

values = [1, 2, 3, 4, 5]
result = 1
i = 0
while True:
    divisor = prod(values) + 1
    i = (i // divisor + 1) * divisor
    if i >= 15**8:
        break
    values[(i % 13) % 5] = (i % 15) + 1
    result += i

encoded = result * int(a_digits) + int(b_digits)
flag = ""
while encoded:
    flag += chr(encoded % 96 + 0x20)
    encoded //= 96

print(flag)
