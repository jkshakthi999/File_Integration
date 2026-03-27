import random
def save_scores(player, score):
    with open("scores.txt", "a") as file:
        file.write(f"{player}: {score}\n")
def read_scores():
    try:
        with open("scores.txt", "r") as file:
            print("\n--- Previous Scores ---")
            print(file.read())
    except FileNotFoundError:
        print("No scores recorded yet.")
if __name__ == "__main__":
    player_name = input("Enter your name: ")
    player_score = random.randint(0, 10) 
    save_scores(player_name, player_score)
    read_scores()
