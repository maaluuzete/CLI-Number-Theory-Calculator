import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from number_theory import(
    get_gcd,
    get_lcm,
    is_prime,
    get_prime_factors,
    modular_exponentiation,
    modular_inverse,
    sieve_of_eratosthenes
)
def read_int(prompt:str) -> int:
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Error: please enter a valid integer.")

def menu():
    print("--- Number Theory Calculator ---")
    print("1. GCD")
    print("2. LCM")
    print("3. Modular Exponentiation")
    print("4. Modular Inverse")
    print("5. Is prime?")
    print("6. Primes up to n(sieve)")
    print("7. Prime Factorization")
    print("Q. Quit")

def main():
    while True:
        menu()
        choice=input("Select an option: ").strip().upper()
        if choice=="Q":
            print("Exiting program")
            break
        try:
            if choice=="1":
                a=read_int("Enter the first nummber: ")
                b=read_int("Enter the second number: ")
                print(f"Result: GCD({a}, {b}) = {get_gcd(a, b)}")

            elif choice =="2":
                a=read_int("Enter the first number: ")
                b=read_int("Enter the second number: ")
                print(f"Result: LCM({a}, {b}) = {get_lcm(a,b)} ")
            
            elif choice=="3":
                base=read_int("Base: ")
                exp=read_int("Exponent: ")
                mod=read_int("Modulus: ")
                result=modular_exponentiation(base, exp, mod)
                print(f"Result: ({base}^{exp}) mod {mod} = {result}")
            
            elif choice=="4":
                a=read_int("Number: ")
                m=read_int("Modulus: ")
                inv=modular_inverse(a, m)
                if inv is None:
                    print("Modular inverse does not exist (numbers are not coprime).")
                else:
                    print(f"Modular inverse of {a} mod {m} is {inv}")
            
            elif choice == "5":
                n=read_int("Enter a number: ")
                print(f"{n} is prime? {'Yes' if is_prime(n) else 'No'}")
            
            elif choice=="6":
                n=read_int("Generates primes up to: ")
                primes=sieve_of_eratosthenes(n)
                print(f"Primes up to {n}: ")
                print(primes)
            elif choice=="7":
                n=read_int("Enter a number: ")
                factors=get_prime_factors(n)
                print(f"Prime factors of {n}: {factors}")
            else:
                print("Invalid Option.")
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()


