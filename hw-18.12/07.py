f = {-100001: 1}
for n in range(-100000, 21):
    if n > 10:
        f[n] = f[n - 1] + 3 * f[n - 3] + 2
    else:
        f[n] = -f[n - 1]

print(f[20])
