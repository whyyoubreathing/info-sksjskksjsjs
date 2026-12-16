f = [0, 1, 1]
g = [2, 1 - 2 * 2, 0]
for n in range(3, 97):
    if n % 2 == 1:
        f.append(f[n - 1] - n)
        g.append(f[n - 1] - 2 * g[n - 2])
    else:
        f.append(f[n - 2] + g[n - 1] + 2)
        g.append(2 * f[n - 2] - 2 * g[n - 1])

print(f[96])
