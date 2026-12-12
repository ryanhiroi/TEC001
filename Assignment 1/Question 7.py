import random


def draw_lock_codes():
    code_3 = ""
    for i in range(3):
        code_3 += str(random.randint(0, 9))

    code_4 = ""
    for i in range(4):
        code_4 += str(random.randint(1, 6))

    print(f"3-digit code: {code_3}")
    print(f"4-digit code: {code_4}")


draw_lock_codes()
