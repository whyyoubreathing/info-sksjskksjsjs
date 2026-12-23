def f(x, y):
    return (x * y > a) and (x > y) and (x < 8)


for a in range(1, 2001):
    if all(not f(x, y) for x in range(1, 51) for y in range(1, 51)):
        print(a)
        break
