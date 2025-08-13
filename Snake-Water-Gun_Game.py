import random
import csv

'''
1 for Snake
-1 for Water
0 for Gun
'''

youDict = {"s": 1, "w": -1, "g": 0}
reverseDict = {1: "Snake", 0: "Gun", -1: "Water"}

rounds = 5
user_score = 0
computer_score = 0
results = []

print("=== Snake - Water - Gun Game ===")
print("Enter 's' for Snake, 'w' for Water, 'g' for Gun")

for i in range(1, rounds + 1):
    print(f"\nRound {i} of {rounds}")
    computer = random.choice([-1, 0, 1])
    youstr = input("Enter your choice: ").lower()

    if youstr not in youDict:
        print("Invalid choice! Round skipped.")
        continue

    you = youDict[youstr]
    print(f"You chose {reverseDict[you]} | Computer chose {reverseDict[computer]}")

    if computer == you:
        print("It's a Tie!")
        result = "Tie"
    else:
        if (computer == -1 and you == 1) or \
           (computer == 0 and you == -1) or \
           (computer == 1 and you == 0):
            print("You Win!")
            user_score += 1
            result = "Win"
        else:
            print("You Lose!")
            computer_score += 1
            result = "Lose"

    results.append([i, reverseDict[you], reverseDict[computer], result])

# Final results
print("\n=== Game Over ===")
print(f"Your Score: {user_score} | Computer Score: {computer_score}")
win_rate = (user_score / rounds) * 100
print(f"Your Win Rate: {win_rate:.2f}%")

# Save results to CSV
with open("game_results.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Round", "Your Choice", "Computer Choice", "Result"])
    writer.writerows(results)

print("Game results saved to 'game_results.csv'")
