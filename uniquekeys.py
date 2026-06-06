# Function to find unique elements
def get_unique_elements(arr):
    unique = []

    for item in arr:
        if item not in unique:
            unique.append(item)

    return unique


# Taking input from user
user_input = input("Enter numbers separated by spaces: ")

# Convert input into list
arr = list(map(int, user_input.split()))

# Function call
result = get_unique_elements(arr)

# Display output
print("Unique elements are:")
print(result)