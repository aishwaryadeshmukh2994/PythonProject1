# 1. Your input string
text = "I am a python coder "

# 2. Remove all spaces
clean_text = text.replace(" ", "")

# 3. Dictionary to store counts
char_counts = {}

# 4. Loop to count every character
for char in clean_text:
    # If the letter is already in our dictionary, add 1 to its count
    if char in char_counts:
        char_counts[char] += 1
    # If it's the first time we see this letter, set it to 1
    else:
        char_counts[char] = 1

# 5. Fetch and print only the duplicates (where count > 1)
print("Duplicates and their counts:")
for char, count in char_counts.items():
    if count > 1:
        print(f"'{char}': {count}")