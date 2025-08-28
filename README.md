# Higher or Lower: Followers Game

## Overview

This is a simple command-line game where the player guesses who has more social media followers between two given candidates. The game continues as long as the player guesses correctly, and the score increases with each correct guess. The challenge ends when the player makes a wrong guess.

## Demo

![alt text](Higher.gif)

## How It Works

1. The game starts with a random candidate displayed.
2. A second candidate is chosen at random.
3. The player is shown:

   * Candidate A’s name, description, and country.
   * Candidate B’s name, description, and country.
4. The player types **A** or **B** to guess who has more followers.
5. If the guess is correct:

   * The score increases by 1.
   * Candidate B becomes the new Candidate A.
   * A new Candidate B is chosen.
6. If the guess is wrong, the game ends and the final score is shown.

## How to Run

1. Make sure you have **Python 3.7+** installed.
2. Clone or download the project files.
3. Ensure the project includes the following files:

   * `main.py` (game logic)
   * `art.py` (ASCII art logos)
   * `game_data.py` (list of candidates with follower counts)
4. Run the game in your terminal:

```bash
python main.py
```

## Resources

* [ASCII Art Generator](https://ascii.co.uk/art) – used for the logo and VS symbols.

---

Would you like me to also clean up your code so it **hides the follower counts** (like the real Higher-Lower game) instead of showing them while playing?
