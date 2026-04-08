# Create a list of 5 numbers
numbers = [10, 20, 30, 40, 50]

try:
    # Ask user for index
    index = int(input("Enter an index (0-4): "))
    
    # Access the element
    print("Value at index:", numbers[index])

except IndexError:
    print("Invalid index!")

except ValueError:
    print("Please enter a valid integer!")