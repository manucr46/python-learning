# 1. While Loop
i = 1

while i <= 5:
    print(i)
    i += 1


# 2. Break Statement
for i in range(1, 10):
    if i == 5:
        break
    print(i)


# 3. Continue Statement
for i in range(1, 6):
    if i == 3:
        continue
    print(i)


# 4. Nested Loop
for i in range(1, 4):
    for j in range(1, 4):
        print(i, j)