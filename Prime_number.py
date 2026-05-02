def is_prime(num):
    # Numbers less than or equal to 1 are not prime
    if num <= 1:
        return False

    # Check factors up to the square root of num
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False

    return True


num = int(input("Enter a number: "))

if is_prime(num):
    print(f"{num} is a prime number.")
else:
    print(f"{num} is not a prime number.")
