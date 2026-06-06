import string
from collections import Counter

# Input text from user
text_data = input("Enter a paragraph:\n")

# Remove punctuation
translator = str.maketrans('', '', string.punctuation)
clean_text = text_data.translate(translator)

# Convert text to lowercase
clean_text = clean_text.lower()

# Tokenization
tokens = clean_text.split()

# Display tokens
print("\nTokens:")
print(tokens)

# Count total number of tokens
total_tokens = len(tokens)
print("\nTotal Number of Tokens:", total_tokens)

# Find most frequent token
counter = Counter(tokens)

most_common_token = counter.most_common(1)

print("\nMost Frequent Token:", most_common_token[0][0])
print("Frequency:", most_common_token[0][1])