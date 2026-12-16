ratio = {32026: 1}
for n in range(32027, 32029):
    ratio[n] = (n - 1) * ratio[n - 1]

print((3 * ratio[32028] - ratio[32027]) // ratio[32026])
