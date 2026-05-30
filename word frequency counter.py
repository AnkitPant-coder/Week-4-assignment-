#=============================================================================
#A Nepali news website wants to find the most common words in an article to 
#understand what topics are trending. Write a function that counts how many 
#times each word appears in a piece of text, then reports the top 3 most 
#frequent words.
#==============================================================================

# Import punctuation for input validation

import string

# Input a text 

text = """
Nepal is a beautiful country. Nepal has Mount Everest.
Everest is the highest mountain in the world.
Many tourists visit Nepal every year to see Everest and other mountains.
Nepal is known for its mountains and natural beauty."""


# Function to count words in the input text

def word_frequency(text):

    # Convert text to lowercase and remove punctuation

    text = text.lower()

    for p in string.punctuation:
        text = text.replace(p, "")

    # Split text into words and store frequency in a dictionary

    words = text.split()
    frequency = {}

    # Count frequency of each word

    for word in words:
        frequency[word] = frequency.get(word, 0) + 1

    #Sort words by frequency 

    top_three = sorted(
        frequency.items(),
        key = lambda x: x[1],
        reverse = True
    ) [:3]
    
    # Return the top three most common words and their counts
    
    return top_three

# Call the function and print the results

result = word_frequency(text)

print("Top 3 most common words and their counts:")

for word, count in result:
    print(f"{word}: {count}")