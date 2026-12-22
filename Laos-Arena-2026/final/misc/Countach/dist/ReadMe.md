# Countach — Telemetry Calculator Protocol

> *"アブラカタブラ (Yeah) ... 開けるよ pandora"*  
> *"抑えきれないのさ (Ooh) ... 謳うカサンドラ"*

---

## Overview

The **Countach v1.0** telemetry oracle runs **16 consecutive rounds** (`Round 1` through `Round 16`).

In each round:
1. A secret quadratic telemetry curve is initialized with unknown 4-bit integer coefficients ($1 \le a, b, c \le 15$):
   $$F(x) = a x^2 + b x + c$$
2. Two memory arrays of length `100` (`x[0..99]` and `y[0..99]`) are populated:
   - `x` contains 4-bit positive integers ($1 \le x[i] \le 15$), where the first 3 elements (`x[0]`, `x[1]`, `x[2]`) are guaranteed to be distinct.
   - `y` contains the corresponding outputs `y[i] = F(x[i])` for each index $i \in [0, 99]$.

---

## Calculator Operations (JSON over TCP)

At each prompt (`Enter JSON: `), you may send a single-line JSON instruction to manipulate the memory arrays `x` and `y`:

### 1. Element-wise Addition / Multiplication (`"add"` / `"mult"`)
Adds or multiplies two elements from `x` or `y` and stores the result in a destination slot:
```json
{
  "operation": "add",
  "source": ["x", "y"],
  "source_index1": 0,
  "source_index2": 0,
  "destination": "x",
  "dest_index": 10
}
```
- `"operation"`: `"add"` or `"mult"`
- `"source"`: 2-element list of array names (`"x"` or `"y"`)
- `"source_index1"`, `"source_index2"`: integer indices ($0 \le \text{idx} < 100$)
- `"destination"`: `"x"` or `"y"`
- `"dest_index"`: integer index ($0 \le \text{idx} < 100$)

### 2. Constant Addition / Multiplication (`"add_const"` / `"mult_const"`)
Adds or multiplies a memory element by an 8-bit constant `const` (`int` or `float`, $|const| \le 255$):
```json
{
  "operation": "mult_const",
  "source": "x",
  "index": 0,
  "const": 0.5,
  "destination": "x",
  "dest_index": 10
}
```

### 3. Opening Pandora's Box (`"submit"`)
Reads out a single memory register `source[index]`, **immediately wipes both `x` and `y` arrays to zero**, and triggers Cassandra's final test for the current round:
```json
{
  "operation": "submit",
  "source": "x",
  "index": 20
}
```
**Constraints on `"submit"`:**
- The value must be non-negative (`val >= 0`).
- The integer part `int(val)` must fit in an **8-bit unsigned integer** (`int(val).bit_length() <= 8`, i.e., `0 <= int(val) <= 255`).

**Cassandra's Final Test:**
Once Pandora's Box is opened, the server prints:
```text
the value of x[20] you submitted is: <val>
As a final Test please give the value after applying the secret operation of the random number <R>: 
{"y" : number }
```
where $R \in [16, 255]$. Send back `{"y": F(R)}` to advance to the next round. Complete all 16 rounds to receive the flag!
