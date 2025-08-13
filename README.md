# Snake–Water–Gun Game (Python)

A console-based implementation of the classic Snake–Water–Gun game with **multiple rounds**, **score tracking**, **CSV-based result storage**, and **win rate calculation**.

## Features
- Play against the computer for **5 rounds**.
- Tracks **wins, losses, and ties**.
- Calculates **win rate** at the end of the game.
- Saves game results to a `game_results.csv` file.

## Game Rules
- Snake drinks Water → **Snake Wins**
- Gun shoots Snake → **Gun Wins**
- Water damages Gun → **Water Wins**
- Same choice → **Tie**

## How to Play
1. Run the Python script.
2. Enter:
   - `s` for Snake
   - `w` for Water
   - `g` for Gun
3. Play all 5 rounds to see your final score and win rate.

## Example Output
=== Snake - Water - Gun Game ===
Enter 's' for Snake, 'w' for Water, 'g' for Gun

Round 1 of 5
Enter your choice: s
You chose Snake | Computer chose Water
You Win!

Round 2 of 5
Enter your choice: w
You chose Water | Computer chose Water
It's a Tie!

Round 3 of 5
Enter your choice: g
You chose Gun | Computer chose Snake
You Win!

Round 4 of 5
Enter your choice: s
You chose Snake | Computer chose Snake
It's a Tie!

Round 5 of 5
Enter your choice: g
You chose Gun | Computer chose Water
You Lose!

=== Game Over ===
Your Score: 2 | Computer Score: 1
Your Win Rate: 40.00%
Game results saved to 'game_results.csv'


## Screenshot
![Game Screenshot](screenshot.png)

## Technologies Used
- **Python** (random module, csv module)
- Console-based I/O

## How to Run
1. Install Python 3.
2. Save the script as `snake_water_gun.py`.
3. Open a terminal/command prompt and run:
   ```bash
   python snake_water_gun.py