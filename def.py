def fib(n=10):
    a, b = 0, 1
    while a < n:
        print(a, end=' ')
        a, b = b, a + b
    print()

fib(2000)

fib()


def adder(n,m=2):
    print(n+m)

adder(3)
