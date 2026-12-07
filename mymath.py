def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact = fact * i
    return fact


def is_prime(n):
    if n < 2:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True


def reverse_number(n):
    return int(str(n)[::-1])


n = int(input("Enter a number: "))

print("Factorial:", factorial(n))
print("Prime:", is_prime(n))
print("Reverse:", reverse_number(n))  