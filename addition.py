def add_numbers(a, b):
    return a + b


def main():
    print("Simple Addition Calculator")

    try:
        first_number = float(input("Enter the first number: "))
        second_number = float(input("Enter the second number: "))
    except ValueError:
        print("Please enter valid numeric values.")
        return

    result = add_numbers(first_number, second_number)
    print(f"Result: {first_number} + {second_number} = {result}")


if __name__ == "__main__":
    main()