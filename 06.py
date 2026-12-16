ratio = {234534: 1}
for n in range(234543, 234562, 9):
    ratio[n] = (n + 5) * ratio[n - 9]

print((ratio[234561] + 2 * ratio[234552]) // 436)
