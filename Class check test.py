n = int(input("Enter n: "))
for i in range(1, 13):
    print(n, 'x', i, '=', n * i)

m = int(input("Enter m: "))
total = 0
for i in range(1, m + 1):
    total += 2 * i
print(total)

for x in range(5, 51, 7):
    print(x)

for x in range(80, 9, -8):
    print(x)

for i in range(1, 7):      # 1 to 6
    for j in range(1, 5):  # 1 to 4
        print('@', end=' ')
    print()