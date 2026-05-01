# GLAB 386.2.1 NUMPY RANDOM
import numbers
from numpy import random

# Random Module Functions
# create random numbers between 0 and 1
# generate a single random number
#random_number = random.rand()


Data= random.rand(10)
print(Data)

# randn
# creates array of random numbers
#mean of 0
# standard deviation of 1
random_numbers= random.randn(5)
print(random_numbers * 100)

elements= ['a', 'b', 'c', 'd', 'e', 'f']
# choose a random element from array
random_sample= random.choice(elements)
print(random_sample)

# shuffle the array
random.shuffle(elements)   
print(elements) 

# Define a list of dishes on the menu
menu = [
    "Spaghetti Carbonara",
    "Chicken Alfredo",
    "Margherita Pizza",
    "Cheeseburger",
    "Caesar Salad",
    "Fish and Chips",
    "Pad Thai",
    "Sushi Platter",
    "Vegetable Stir-Fry",
    "Grilled Salmon"
]

def suggest_dish(menu):
    random_dish = random.choice(menu)
    return random_dish
print(suggest_dish(menu))






