import streamlit as st
import random

# Title and description
st.set_page_config(page_title="Story Generator", page_icon="📖")
st.title("📚 Story Generator")
st.markdown("Create your own magical story using your name and favorite color!")

# User inputs
user_name = st.text_input("Enter your name:")
fav_color = st.text_input("What's your favorite color?")

# Story generation button
if st.button("Generate Story"):
    if user_name and fav_color:
        # Data lists
        characters = ["a brave knight", "a young girl", "a clever fox", "a space explorer"]
        places = ["in a dark forest", "on a distant planet", "in an ancient castle", "at the bottom of the ocean"]
        actions = ["found a magical sword", "solved a mystery", "fought a dragon", "discovered a hidden treasure"]

        # Random selections
        character = random.choice(characters)
        place = random.choice(places)
        action = random.choice(actions)

        # Story output
        story = f"""
        Hi {user_name}! Here's your story:

        Once upon a time, there was {character} who wore a {fav_color} cloak.
        One day, they went on an adventure {place} and {action}.
        It was the beginning of a legend that would never be forgotten...

        **THE END.**
        """

        st.markdown(story)
    else:
        st.warning("Please enter both your name and your favorite color.")
