def fibonacci(n):
    def fib(k):
        if k<=1:
            return k
        return fib(k-2)+fib(k-1)
    for i in range(n):
        print(fib(i), end = "")
fibonacci(5)