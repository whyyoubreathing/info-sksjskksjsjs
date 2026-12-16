g = [0] * 47995
for n in range(1, 47995):
    if n <= 9:
        g[n] = 3 * n
    else:
        g[n] = g[n - 2] + 1

print(g[47995 - 1])
