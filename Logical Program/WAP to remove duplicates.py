# 1. Get input (renamed to avoid using the built-in 'input' function name)
user_str = input("Please enter a string: ")
remove_space = user_str.replace(" ", "")

# 2. Use a 'seen' tracker to keep only the first occurrence
result = ""
seen = set()

for char in remove_space:
    if char not in seen:
        result += char   # Add character to our final string
        seen.add(char)   # Mark this character as "already used"

print("String after removing duplicates:", result)
