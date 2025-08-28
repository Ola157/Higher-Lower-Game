import random

from art import logo, vs
from game_data import data

data_list = data


candidate_2 = random.choice(data_list)
score = 0
game_over = False
print(logo)
while not game_over:

    candidate_1 = candidate_2
    candidate_2 = random.choice(data_list)

    print(f"Compare A: {candidate_1["name"]}, a {candidate_1["description"]}, from {candidate_1["country"]}.")
    print(candidate_1["follower_count"])
    print(vs)
    print(f"Against B: {candidate_2["name"]}, a {candidate_2["description"]}, from {candidate_1["country"]}.")
    print(candidate_2["follower_count"])
    guess = input(f"Who has more followers? Type 'A' or 'B': ").upper()

    if guess == "A":
        if candidate_1["follower_count"] > candidate_2["follower_count"]:
            score += 1
            print(f"You're right! Current score: {score}.")

        else:
            print(f"Sorry, that's wrong. Final score: {score}")
            game_over = True

    elif guess == "B":
        if candidate_2["follower_count"] > candidate_1["follower_count"]:
            score += 1

            print(f"You're right! Current score: {score}.")
        else:
            print(f"Sorry, that's wrong. Final score: {score}")
            game_over = True
