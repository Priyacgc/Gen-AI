import random

# List of character names, places, and story themes
characters = ["a brave knight", "a young girl", "a clever fox", "a space explorer"]
places = ["in a dark forest", "on a distant planet", "in an ancient castle", "at the bottom of the ocean"]
actions = ["found a magical sword", "solved a mystery", "fought a dragon", "discovered a hidden treasure"]

# Ask the user for their name and a favorite color
print("Welcome to the Story Generator!")
user_name = input("Enter your name: ")
fav_color = input("What's your favorite color? ")

# Randomly select elements for the story

character = random.choice(characters)
place = random.choice(places)
action = random.choice(actions)

# Create and display the story
story = f"""
Hi {user_name}! Here's your story:

Once upon a time, there was {character} who wore a {fav_color} cloak.
One day, they went on an adventure {place} and {action}.
It was the beginning of a legend that would never be forgotten...

THE END.
"""

print(story)
