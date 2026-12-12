import mymath

import mymath

def main():
    while True:
        print("\n--- Math Module Menu ---")
        print("1 - Factorial")
        print("2 - Check Prime")
        print("3 - Reverse Number")
        print("4 - Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "4":
            print("Goodbye!")
            break

        if choice not in ("1", "2", "3"):
            print("Invalid choice. Please select 1-4.")
            continue

        n = int(input("Enter an integer: "))

        if choice == "1":
            result = mymath.factorial(n)

            if result is None:
                print("Factorial is not defined for negative numbers.")
            else:
                print("Factorial of", n, "is", result)

        elif choice == "2":
            if mymath.is_prime(n):
                print(n, "is a prime number")
            else:
                print(n, "is not a prime number")

        elif choice == "3":
            print("Reverse of", n, "is", mymath.reverse_number(n))


if __name__ == "__main__":
    main()