x=1
y=1
targets = []
for i in range(-2, 3):
    for j in range(-2, 3):
        if abs(i) + abs(j) <= 2:
            targets.append((x + i, y + j))

