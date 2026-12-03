# Question 35: Write a program to shuffle a deck of cards

import random

# Create a deck of cards
suits = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
ranks = ['Ace', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'Jack', 'Queen', 'King']

deck = [f"{rank} of {suit}" for suit in suits for rank in ranks]

# Shuffle the deck
random.shuffle(deck)

print("Shuffled deck of cards:")
for i, card in enumerate(deck, 1):
    print(f"{i}. {card}")
