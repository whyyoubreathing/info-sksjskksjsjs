f = list(range(10))
for n in range(10, 6251):
    f.append(3 * n + f[n - 3])

print((f[6250] + 2 * f[6244]) // f[6238])
