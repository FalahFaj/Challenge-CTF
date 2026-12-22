#!/usr/bin/env python3
import json
import os
import random
import sys

FLAG = os.environ.get(
    "FLAG",
    "LA26{abrakatabra_pandora_box_and_cassandra_quadratic_curve_via_ieee754_53bit_mantissa_and_david_gay_dtoa_paper}",
)

BANNER = r"""
 _______________________________________________________________
|   _____ ____  _    _ _   _ _______       _____ _    _         |
|  / ____/ __ \| |  | | \ | |__   __|/\   / ____| |  | |        |
| | |   | |  | | |  | |  \| |  | |  /  \ | |    | |__| |        |
| | |   | |  | | |  | | . ` |  | | / /\ \| |    |  __  |        |
| | |___| |__| | |__| | |\  |  | |/ ____ \ |____| |  | |        |
|  \_____\____/ \____/|_| \_|  |_/_/    \_\_____|_|  |_|  v1.0  |
|_______________________________________________________________|
  "アブラカタブラ (Yeah) ... 開けるよ pandora"
  "抑えきれないのさ (Ooh) ... 謳うカサンドラ"
"""


def get_array(data, name):
    if name not in ["x", "y"]:
        raise ValueError("Invalid array name")
    return data[name]


def play_round(rnd):
    print(f"\nRound {rnd}:")

    a = random.randint(1, 15)
    b = random.randint(1, 15)
    c = random.randint(1, 15)

    def F(val):
        return a * (val ** 2) + b * val + c

    # Ensure the first 3 inputs are distinct so 3-point interpolation is always unique
    first_three = random.sample(range(1, 16), 3)
    rest = [random.randint(1, 15) for _ in range(97)]
    x = first_three + rest
    y = [F(val) for val in x]

    mem = {"x": x, "y": y}

    while True:
        sys.stdout.write("Enter JSON: ")
        sys.stdout.flush()
        line = sys.stdin.readline()
        if not line:
            sys.exit(0)

        try:
            req = json.loads(line.strip())
            op = req.get("operation")

            if op in ["add", "mult"]:
                src1_name, src2_name = req["source"]
                idx1 = int(req["source_index1"])
                idx2 = int(req["source_index2"])
                dst_name = req["destination"]
                dst_idx = int(req["dest_index"])

                v1 = get_array(mem, src1_name)[idx1]
                v2 = get_array(mem, src2_name)[idx2]

                res = (v1 + v2) if op == "add" else (v1 * v2)
                get_array(mem, dst_name)[dst_idx] = res
                print(json.dumps({"result": "Operation successful"}))

            elif op in ["add_const", "mult_const"]:
                src_name = req["source"]
                idx = int(req["index"])
                const = req["const"]
                dst_name = req["destination"]
                dst_idx = int(req["dest_index"])

                if isinstance(const, bool) or not isinstance(const, (int, float)):
                    print(json.dumps({"error": "Constant must be a number"}))
                    continue
                if abs(const) > 255:
                    print(json.dumps({"error": "Constant must be 8-bit"}))
                    continue

                v = get_array(mem, src_name)[idx]
                res = (v + const) if op == "add_const" else (v * const)
                get_array(mem, dst_name)[dst_idx] = res
                print(json.dumps({"result": "Operation successful"}))

            elif op == "submit":
                src_name = req["source"]
                idx = int(req["index"])
                val = get_array(mem, src_name)[idx]

                if val < 0:
                    print(
                        json.dumps({
                            "error": f"Value at {src_name}[{idx}] is negative, which cannot be shown for performance reasons:"
                        })
                    )
                    return False
                if int(val).bit_length() > 8:
                    bits = int(val).bit_length()
                    print(
                        json.dumps({
                            "error": f"Value at {src_name}[{idx}] is {bits} bits, which cannot be represented as 8-bit:"
                        })
                    )
                    return False

                # Opening Pandora's Box erases all calculator memory
                mem["x"] = [0] * 100
                mem["y"] = [0] * 100

                R = random.randint(16, 255)
                expected = F(R)

                print(f"the value of {src_name}[{idx}] you submitted is: {val}")
                print(
                    f"As a final Test please give the value after applying the secret operation of the random number {R}: \n"
                    + '{"y" : number }'
                )
                sys.stdout.flush()

                ans_line = sys.stdin.readline()
                if not ans_line:
                    return False
                ans_req = json.loads(ans_line.strip())
                user_y = int(ans_req["y"])

                if user_y == expected:
                    return True
                else:
                    print(
                        json.dumps({
                            "error": f"Incorrect value submitted. Expected {expected}, but got {user_y}"
                        })
                    )
                    return False
            else:
                print(json.dumps({"error": "Unknown operation"}))

        except Exception as e:
            print(json.dumps({"error": f"Invalid request: {str(e)}"}))
            return False


def main():
    print(BANNER)
    sys.stdout.flush()
    for rnd in range(1, 17):
        if not play_round(rnd):
            sys.exit(0)
    print(json.dumps({"flag": FLAG}))
    sys.stdout.flush()


if __name__ == "__main__":
    main()
