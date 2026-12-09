for i in range(10):
    if i == 2:
        continue
    print(i)
    if i == 4:
        break


for n in range(10):
    print(n)

    if n == 11:
        break

else:
    print("No break")


for n in range(2, 10):
    for x in range(2,n):
        if n % x == 0:
            print(n, 'equals', x, '*', n//x)
            break

    else:
        print(n, 'is a prime number')