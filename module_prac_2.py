# Read names from file
with open("names.txt", "r") as file:
    names = file.readlines()

# Clean names
cleaned_names = []

for name in names:
    name = name.strip()        # Remove extra spaces
    name = name.capitalize()   # First letter uppercase, rest lowercase
    cleaned_names.append(name)

# Remove duplicates
unique_names = list(set(cleaned_names))

# Sort alphabetically
unique_names.sort()

# Save to new file
with open("clean_names.txt", "w") as file:
    for name in unique_names:
        file.write(name + "\n")

print("Cleaned names saved to clean_names.txt")