import random


def approximate_pi():
    total = int(input("Enter the number of random points: "))
    inside = 0
    for i in range(total):
        x = random.uniform(-1, 1)
        y = random.uniform(-1, 1)
        if x ** 2 + y ** 2 < 1:
            inside += 1
    print(f"Approximation of pi: {4 * inside / total}")


approximate_pi()
