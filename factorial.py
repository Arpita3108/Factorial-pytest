def factorial(n):
    # Base Case
    if n == 0 or n == 1:
        return 1
    
    # Recursive Case
    return n * factorial(n - 1)

# This part runs only when you execute factorial.py directly
if __name__ == "__main__":
    num = int(input("Enter a number: "))
    print("Factorial:", factorial(num))
