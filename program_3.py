# Program #3: Capital Quiz
# Write a program that creates a dictionary containing the U.S. states as keys, 
# and their capitals as values.  
# The program should then randomly quiz the user by displaying the name of a state 
# and asking the user to enter the state's capital.  
# The program should count of the number of correct and incorrect responses.  
# (You could alternatively use another country and provinces, 
# or countries of the world and capitals).

import random

def capital_quiz():
    questions = int(input('how many questions? '))

    states_and_capitals = {"Alabama": "Montgomery","Alaska": "Juneau","Arizona": "Phoenix","Arkansas": "Little Rock","California": "Sacramento","Colorado": "Denver",
    "Connecticut": "Hartford","Delaware": "Dover","Florida": "Tallahassee","Georgia": "Atlanta","Hawaii": "Honolulu","Idaho": "Boise",
    "Illinois": "Springfield","Indiana": "Indianapolis", "Iowa": "Des Moines", "Kansas": "Topeka", "Kentucky": "Frankfort","Louisiana": "Baton Rouge",
    "Maine": "Augusta","Maryland": "Annapolis","Massachusetts": "Boston","Michigan": "Lansing","Minnesota": "St. Paul","Mississippi": "Jackson","Missouri": "Jefferson City",
    "Montana": "Helena","Nebraska": "Lincoln", "Nevada": "Carson City","New Hampshire": "Concord","New Jersey": "Trenton","New Mexico": "Santa Fe",
    "New York": "Albany","North Carolina": "Raleigh","North Dakota": "Bismarck","Ohio": "Columbus","Oklahoma": "Oklahoma City",
    "Oregon": "Salem","Pennsylvania": "Harrisburg","Rhode Island": "Providence","South Carolina": "Columbia","South Dakota": "Pierre",
    "Tennessee": "Nashville","Texas": "Austin","Utah": "Salt Lake City","Vermont": "Montpelier","Virginia": "Richmond","Washington": "Olympia",
    "West Virginia": "Charleston","Wisconsin": "Madison","Wyoming": "Cheyenne"}

    states = list(states_and_capitals.keys())
    capitals = list(states_and_capitals.values())
    score = 0
    for x in range(questions):
        index = random.randint(0, 49)
        answer = input(f"what is the capital of {states[index]}")
        if answer == capitals[index]:
            print("Correct!")
            score += 1
        else:
            print("Incorrect!")
    
    print("Your score was", score, "out of", questions)


def main():
    capital_quiz()

main()