import sys
import time

def print_slow(text, speed=0.015):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(speed)
    print()

def ask(question, answer):
    print_slow(question)
    sys.stdout.write("> ")
    sys.stdout.flush()
    ans = input().strip()

    # Validasi case-insensitive
    if ans.lower() == answer.lower() or ans == answer:
        return True
    else:
        print_slow("Wrong timeline...")
        return False

def main():
    print_slow("Let's test your knowledge about the past...")

    if not ask("[1/10] her vtuber name in 2020? (Format: First Last)", "Mago Hiyoko"): return
    if not ask("[2/10] her debute date in YouTube? (Format: YYYY/MM/DD)", "2020/12/13"): return
    if not ask("[3/10] her retirement (rebranding)? (Format: YYYY/MM/DD)", "2021/09/10"): return
    if not ask("[4/10] her vtuber name after rebranding? (Format: First Last)", "Shirai Vai"): return
    if not ask("[5/10] her debute date in YouTube? (Format: YYYY/MM/DD)", "2021/09/10"): return
    if not ask("[6/10] her original name (using japanese)?", "白井ヴァイ"): return
    if not ask("[7/10] her fan name? (Format: SingleWord)", "Vaimily"): return
    if not ask("[8/10] her youtube username? (Format: CamelCase, no space)", "ShiraiVai"): return
    if not ask("[9/10] her X account? (Format: lowercase, no space)", "shiraivai"): return
    if not ask("[10/10] her retirement date? (Format: YYYY/MM/DD)", "2021/12/26"): return

    # Yandere Narrative Ending
    print_slow("\n...")
    time.sleep(1.5)
    print_slow("You found them all... you really dug deep into her past, didn't you?", 0.04)
    time.sleep(1)
    print_slow("Nande sonna koto iu no, nee...?", 0.05)
    time.sleep(1.5)
    print_slow("Kore wa shūchaku jyanai...", 0.06)
    time.sleep(0.5)
    print_slow("AI YO! AI NA NO!!!", 0.02)

    time.sleep(3) # Hening bentar yang dramatis

    print_slow("...", 0.1)
    time.sleep(1.5)
    print_slow("...Nee, Zeta-chan... aishiteru. ❤️", 0.08)
    time.sleep(1)

    print_slow("\nLA26{\"A a a! Mission Sutaato! Aku Vestia Zeta dari holoID gen 3!\"}")

if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
