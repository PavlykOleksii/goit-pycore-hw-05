def caching_fibonacci():
    cache = {}
    def fibonacci(n):
        if n <= 0:
            return 0

        if n == 1:
            return 1

        if n in cache:
            return cache[n]

        cache[n] = fibonacci(n - 1) + fibonacci(n - 2) # Обчислюємо значення рекурсивно та кешуємо його для повторного використання
        
        return cache[n]
       
    return fibonacci

fib_result = caching_fibonacci()

# print(fib_result(3))
# print(fib_result(5))
# print(fib_result(10))
# print(fib_result(15))

if __name__ == "__main__":
    # Виклик функції для обчислення чисел Фібоначчі
    print(fib_result(20))
    print(fib_result(25))
    print(fib_result(30))