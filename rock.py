import random

choices = ['rock', 'paper', 'scissors']
user_score = 0
computer_score = 0

def get_winner(user, computer):
    if user == computer:
        return "tie"
    elif (user == 'rock' and computer == 'scissors') or \
         (user == 'scissors' and computer == 'paper') or \
         (user == 'paper' and computer == 'rock'):
        return "user"
    else:
        return "computer"

def main():
    global user_score, computer_score
    print("Welcome to Rock-Paper-Scissors!")
    while True:
        user = input("Choose rock, paper, or scissors: ").lower()
        if user not in choices:
            print("Invalid choice. Try again.\n")
            continue
        computer = random.choice(choices)
        print(f"You chose: {user}")
        print(f"Computer chose: {computer}")

        winner = get_winner(user, computer)
        if winner == "tie":
            print("It's a tie!\n")
        elif winner == "user":
            print("You win!\n")
            user_score += 1
        else:
            print("You lose!\n")
            computer_score += 1

        print(f"Score - You: {user_score} | Computer: {computer_score}\n")
        play_again = input("Play again? (y/n): ").lower()
        if play_again != 'y':
            print("Thanks for playing!")
            break

if __name__ == "__main__":
    main() 