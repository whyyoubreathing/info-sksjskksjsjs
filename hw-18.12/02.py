f = [0, 1, 2]
g = [0, 1, 2]
for n in range(3, 16):
    g.append(f[n - 1] - g[n - 2])
    f.append(g[n] + f[n - 2])

print(g[15])
