from utils import square, is_even, celsius_to_fahrenheit, greet

def main():
    user_name = input("daudhish: ")
    print(greet(user_name))
    user_input = input("Enter a number: ")
    number = float(user_input)

    sq = square(number)
    even_status = is_even(int(number) if number.is_integer() else number)
    fahr = celsius_to_fahrenheit(number)

    print(f"Number entered: {number}")
    print(f"Square: {sq}")
    print(f"Is even?: {even_status}")
    print(f"Fahrenheit equivalent (treating number as Celsius): {fahr}")

if __name__ == "__main__":
    main()