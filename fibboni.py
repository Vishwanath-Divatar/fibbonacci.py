def get_fibb(n):
    fib_series = []
    a, b = 0, 1
    for _ in range(n):
        fib_series.append(a)
        a, b = b, a + b
    return fib_series


def main():
    n = 5
    fib_series=get_fibb(n)

    print("Sum of Series:",sum(fib_series) )


if __name__ == "__main__":
    main()