def g(n):
    k = 0
    while n < 301208:
        n += 7
        k += 1
    return 10 * n + 50 - 21 * k


def f(n):
    if n <= 40:
        return 3 * (g(n - 2) - 15)
    return f(n - 4) + 2020


print(f(2026))
