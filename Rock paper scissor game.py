import random

# Available choices
choices = ["rock", "paper", "scissors"]

# Score tracking
user_score = 0
computer_score = 0

# Function to determine winner
def determine_winner(user, computer):
    if user == computer:
        return "tie"
    elif (user == "rock" and computer == "scissors") or \
         (user == "scissors" and computer == "paper") or \
         (user == "paper" and computer == "rock"):
        return "user"
    else:
        return "computer"

# Main game loop
def play_game():
    global user_score, computer_score
    print("\n🎮 Welcome to Rock, Paper, Scissors!")
    
    while True:
        print("\nChoose one: rock 🪨, paper 📄, or scissors ✂️")
        user_choice = input("Your choice: ").strip().lower()

        if user_choice not in choices:
            print("❌ Invalid choice. Please try again.")
            continue

        computer_choice = random.choice(choices)
        print(f"\n🧍 You chose: {user_choice}")
        print(f"💻 Computer chose: {computer_choice}")

        result = determine_winner(user_choice, computer_choice)

        if result == "tie":
            print("🤝 It's a tie!")
        elif result == "user":
            print("✅ You win this round!")
            user_score += 1
        else:
            print("❌ Computer wins this round!")
            computer_score += 1

        print(f"\n📊 Scores:")
        print(f"🧍 You: {user_score}")
        print(f"💻 Computer: {computer_score}")

        # Ask to play again
        play_again = input("\n🔁 Do you want to play again? (yes/no): ").strip().lower()
        if play_again not in ['yes', 'y']:
            print("\n👋 Thanks for playing! Final scores:")
            print(f"🧍 You: {user_score}")
            print(f"💻 Computer: {computer_score}")
            print("Goodbye!")
            break

if __name__ == "__main__":
    play_game()
