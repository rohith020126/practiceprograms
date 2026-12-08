import random
vs='''____   ____     
\   \ /   /_____
 \   Y   /  ___/
  \     /\___ \ 
   \___//____  >
             \/ '''
logo='''  ___                       ___           ___           ___           ___     
     /\__\          ___        /\  \         /\__\         /\  \         /\  \    
    /:/  /         /\  \      /::\  \       /:/  /        /::\  \       /::\  \   
   /:/__/          \:\  \    /:/\:\  \     /:/__/        /:/\:\  \     /:/\:\  \  
  /::\  \ ___      /::\__\  /:/  \:\  \   /::\  \ ___   /::\~\:\  \   /::\~\:\  \ 
 /:/\:\  /\__\  __/:/\/__/ /:/__/_\:\__\ /:/\:\  /\__\ /:/\:\ \:\__\ /:/\:\ \:\__\
 \/__\:\/:/  / /\/:/  /    \:\  /\ \/__/ \/__\:\/:/  / \:\~\:\ \/__/ \/_|::\/:/  /
      \::/  /  \::/__/      \:\ \:\__\        \::/  /   \:\ \:\__\      |:|::/  / 
      /:/  /    \:\__\       \:\/:/  /        /:/  /     \:\ \/__/      |:|\/__/  
     /:/  /      \/__/        \::/  /        /:/  /       \:\__\        |:|  |    
     \/__/                     \/__/         \/__/         \/__/         \|__|    
      ___       ___           ___           ___           ___                     
     /\__\     /\  \         /\__\         /\  \         /\  \                    
    /:/  /    /::\  \       /:/ _/_       /::\  \       /::\  \                   
   /:/  /    /:/\:\  \     /:/ /\__\     /:/\:\  \     /:/\:\  \                  
  /:/  /    /:/  \:\  \   /:/ /:/ _/_   /::\~\:\  \   /::\~\:\  \                 
 /:/__/    /:/__/ \:\__\ /:/_/:/ /\__\ /:/\:\ \:\__\ /:/\:\ \:\__\                
 \:\  \    \:\  \ /:/  / \:\/:/ /:/  / \:\~\:\ \/__/ \/_|::\/:/  /                
  \:\  \    \:\  /:/  /   \::/_/:/  /   \:\ \:\__\      |:|::/  /                 
   \:\  \    \:\/:/  /     \:\/:/  /     \:\ \/__/      |:|\/__/                  
    \:\__\    \::/  /       \::/  /       \:\__\        |:|  |                    
     \/__/     \/__/         \/__/         \/__/         \|__|                    '''


data = [
    {
        "name": "Instagram",
        "follower_count": 700,
        "description": "Social media platform",
        "country": "United States"
    },
    {
        "name": "Cristiano Ronaldo",
        "follower_count": 650,
        "description": "Footballer",
        "country": "Portugal"
    },
    {
        "name": "Lionel Messi",
        "follower_count": 505,
        "description": "Footballer",
        "country": "Argentina"
    },
    {
        "name": "Kylie Jenner",
        "follower_count": 393,
        "description": "Media personality",
        "country": "United States"
    },
    {
        "name": "Dwayne Johnson",
        "follower_count": 395,
        "description": "Actor and professional wrestler",
        "country": "United States"
    },
    {
        "name": "Selena Gomez",
        "follower_count": 417,
        "description": "Singer and actress",
        "country": "United States"
    },
    {
        "name": "Ariana Grande",
        "follower_count": 376,
        "description": "Singer and actress",
        "country": "United States"
    },
    {
        "name": "Taylor Swift",
        "follower_count": 281,
        "description": "Singer-songwriter",
        "country": "United States"
    },
    {
        "name": "Virat Kohli",
        "follower_count": 270,
        "description": "Cricketer",
        "country": "India"
    },
    {
        "name": "NASA",
        "follower_count": 96,
        "description": "Space agency",
        "country": "United States"
    },
    {
        "name": "National Geographic",
        "follower_count": 277,
        "description": "Magazine and media brand",
        "country": "United States"
    },
    {
        "name": "Nike",
        "follower_count": 306,
        "description": "Sportswear brand",
        "country": "United States"
    },
    {
        "name": "Beyonce",
        "follower_count": 310,
        "description": "Singer",
        "country": "United States"
    },
    {
        "name": "Shakira",
        "follower_count": 95,
        "description": "Singer",
        "country": "Colombia"
    },
    {
        "name": "YouTube",
        "follower_count": 30,
        "description": "Video-sharing platform",
        "country": "United States"
    },
    {
        "name": "MrBeast",
        "follower_count": 65,
        "description": "YouTuber",
        "country": "United States"
    },
    {
        "name": "Billie Eilish",
        "follower_count": 125,
        "description": "Singer",
        "country": "United States"
    },
    {
        "name": "LeBron James",
        "follower_count": 159,
        "description": "Basketball player",
        "country": "United States"
    },
    {
        "name": "FC Barcelona",
        "follower_count": 145,
        "description": "Football club",
        "country": "Spain"
    },
    {
        "name": "Real Madrid",
        "follower_count": 180,
        "description": "Football club",
        "country": "Spain"
    }
]
def format_account(account):
    account_name = account["name"]
    account_description = account["description"]
    account_country = account["country"]
    return f"{account_name}, a {account_description}, from {account_country}."
def check_answer(guess, a_followers, b_followers):
    if a_followers > b_followers:
        return guess == "A"
    else:
        return guess == "B"
def play_game():
    print(logo)
    score = 0
    game_should_continue = True
    account1 = random.choice(data)
    while game_should_continue:
        account2 = random.choice(data)
        while(account1 == account2):
            account2 = random.choice(data)
        print(f"Compare A: {format_account(account1)}.")
        print(vs)
        print(f"Compare B: {format_account(account2)}.") 
        guess=input("Who has more followers? Type 'A' or 'B': ").upper()
        a_follower_count = account1["follower_count"]
        b_follower_count = account2["follower_count"]
        is_correct = check_answer(guess, a_follower_count, b_follower_count)
        if is_correct:
            score += 1
            print(f"You are right! Current score: {score}.")
            account1 = account2
        else:
            print(f"Sorry, that's wrong. Final score: {score}.")
            game_should_continue = False
play_game()
while input("Do you want to play again? Type 'y' or 'n': ").lower() == 'y':
    print("\033c", end="")
    play_game()