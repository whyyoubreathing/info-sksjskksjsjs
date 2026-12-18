def ugol(a, b, c):
    return a + b + c == 180


def f(x):
    return ugol(37, a, x + 45) == (ugol(a, x, 90) and not (a + 23 < 120))


for a in range(1, 181):
    if all(f(x) == 1 for x in range(1, 181)):
        print(a)
        break
