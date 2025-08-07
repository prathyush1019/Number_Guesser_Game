import random
import json
import matplotlib.pyplot as plt
from tkinter import *
import os
import sys
from playsound import playsound

def play_sound(sound_file):

    try:
        if os.path.exists(sound_file):
            playsound(sound_file)
        else:
            print(f"Sound file not found: {sound_file}")
    except Exception as e:
        print(f"Could not play sound: {e}")


def game_start(name):
    difficulty = None
    diff = input("Enter your Difficulty Level\n1.Easy\n2.Medium\n3.Hard\n")
    if diff.strip().lower() == "easy" or diff == '1':
        print("You've choosen Easy Difficulty Level")
        difficulty = "easy"
    elif diff.strip().lower() == "medium" or diff == '2':
        print("You've choosen Medium Difficulty Level")
        difficulty = "medium"
    elif diff.strip().lower() == "hard" or diff == '3':
        print("You've choosen Hard Difficulty Level")
        difficulty = "hard"
    else:
        print("Invalid option\nChoose one of the options")
        game_start(name)
        return

    sound_dir = os.path.join(os.path.dirname(__file__), 'sounds')
    os.makedirs(sound_dir, exist_ok=True)
    

    sound_level = os.path.join(sound_dir, 'soft_notification.mp3')
    sound_wrong = os.path.join(sound_dir, 'gta_v.mp3')
    sound_correct = os.path.join(sound_dir, 'correct (1).mp3')
    stats = os.path.join(os.path.dirname(__file__), 'Data', 'stats.json')

    with open(stats, "r") as f:
        data = json.load(f)
    data[name]["games_played"] += 1

    if difficulty == "easy":
        play_sound(sound_level)
        choice = random.randint(1, 50)
        attempts = 10
        total = 0

    elif difficulty == "medium":
        play_sound(sound_level)
        choice = random.randint(1, 100)
        attempts = 7
        total = 0

    elif difficulty == "hard":
        play_sound(sound_level)
        choice = random.randint(1, 200)
        attempts = 5
        total = 0

    while attempts > 0:
        try:
            guess1 = input("Enter your guess: ")
            if guess1.strip().lower() == "exit":
                exit()
            else:
                guess = int(guess1)
        except ValueError:
            print("Please enter a valid number.")
            continue

        if (difficulty == "easy" and (guess <= 0 or guess > 50)) or \
           (difficulty == "medium" and (guess <= 0 or guess > 100)) or \
           (difficulty == "hard" and (guess <= 0 or guess > 200)):
            print(f"Enter a number in the valid range!")
            continue

        if guess1.strip().lower() == "exit":
            exit()

        if guess == choice:
            play_sound(sound_correct)
            print("Congratulations! You guessed it right.")
            data[name]["wins"] += 1
            data[name]["total attempt"] += total
            with open(stats, "w") as f:
                json.dump(data, f, indent=4)
            last1 = str(input("Do you want to play again? (y/n)"))
            if last1.lower() == "y":
                game_start(name)
            else:
                exit()

        elif guess < choice:
            play_sound(sound_wrong)
            diff_val = choice - guess
            if diff_val >= 10:
                print("You're Very Far , Guess Higher")
            elif diff_val > 5:
                print("You're Very Close , Guess Higher")
            else:
                print("You're Hot")
            attempts -= 1
            total += 1

        elif guess > choice:
            play_sound(sound_wrong)
            diff_val = guess - choice
            if diff_val >= 10:
                print("You're Very Far , Guess Lower")
            elif diff_val > 5:
                print("You're Very Close , Guess Lower")
            else:
                print("You're Hot")
            attempts -= 1
            total += 1

        print("You have", attempts, "Attempts left.")

        fig, ax = plt.subplots(figsize=(6, 1.5))
        ax.barh(y=0, width=choice, color='lightgray')
        ax.barh(y=0, width=guess, color='skyblue')
        ax.text(guess + 1, 0, f"Guessed: {guess}", va='center', ha='left', fontsize=10)
        ax.axis('off')
        plt.xlim(0, max(choice, guess) + 5)
        plt.show()

        if attempts == 0:
            play_sound(sound_wrong)
            print("Game Over")
            print(f"The correct number was: {choice}")
            data[name]["losses"] += 1
            data[name]["total attempt"] += total
            with open(stats, "w") as f:
                json.dump(data, f, indent=4)
            last1 = str(input("Do you want to play again? (y/n)"))
            if last1.lower() == "y":
                game_start(name)
            else:
                exit()
