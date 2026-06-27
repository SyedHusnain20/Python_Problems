# 9. Generator: Infinite Primes
# Write a generator function generate_primes() that yields prime numbers infinitely.
# Then, write a short script using this generator to print the first 50 prime numbers.

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def generate_primes():
    num = 2
    while True:             
        if is_prime(num):
            yield num       
        num += 1            

def print_first_50_primes():
    prime_generator = generate_primes() 
    count = 0
    
    for prime in prime_generator:
        print(prime)
        count += 1
        if count == 50:
            break

print_first_50_primes()