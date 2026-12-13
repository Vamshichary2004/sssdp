a = [[10, 20], [30, 40, 50], [60, 70, 80, 90]]

print(a)

for x in a:
    print(x)

for x in a:
    for y in x:
        print(y, end='\t')
    print()

for i in range(0, 3, 1):
    for j in range(len(a[i])):
        print(a[i][j], end='\t')
    print()
