def is_prime(number):
    # Handle cases less than 2
    if number < 2:
        return False
    
    # Check for divisibility from 2 to square root of number
    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            return False
    return True

# Example usage
if __name__ == "__main__":
    try:
        num = int(input("Enter a number to check if it's prime: "))
        if is_prime(num):
            print(f"{num} is a prime number")
        else:
            print(f"{num} is not a prime number")
    except ValueError:
        print("Please enter a valid integer")