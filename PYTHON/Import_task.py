'''
import random
print("===== ROCK, PAPER, SCISSORS GAME =====")
choices = ["rock", "paper", "scissors"]
user = input("Enter your choice (rock/paper/scissors): ").lower()
if user not in choices:
    print("Invalid choice! Please select rock, paper, or scissors.")
else:
    computer = random.choice(choices)
    print("\nYour choice:", user)
    print("Computer choice:", computer)
    if user == computer:
        print("Result: It's a Draw!")
    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        print("Result: Congratulations! You Win!")
    else:
        print("Result: Computer Wins!")

import random
print("===== RANDOM STORY GENERATOR =====")
when = [
    "Once upon a time",
    "Many years ago",
    "One beautiful morning",
    "During the ancient days",
    "Late one mysterious night"
]

who = [
    "Devara",
    "Rocky Bhai",
    "Bahubali",
    "a brave warrior",
    "a mysterious traveler"
]

where = [
    "in a mysterious kingdom",
    "in a dense forest",
    "near a beautiful palace",
    "on a distant island",
    "in a small village"
]

what = [
    "discovered a hidden treasure",
    "fought against a powerful enemy",
    "saved an entire kingdom",
    "found a mysterious ancient book",
    "went on an unforgettable adventure"
]

ending = [
    "and became a legendary hero.",
    "and everyone celebrated the victory.",
    "and the kingdom lived happily ever after.",
    "and their journey became a famous story.",
    "and a new adventure began."
]

story = (
    f"{random.choice(when)}, "
    f"{random.choice(who)} was "
    f"{random.choice(where)}. "
    f"One day, they {random.choice(what)}, "
    f"{random.choice(ending)}"
)

print("Your Random Story:")
print(story)


import random

print("\n" + "=" * 65)
print("                 RANDOM STORY GENERATOR")
print("=" * 65)
print("       Love | Friendship | Action | Adventure | Mystery")
print("=" * 65)

# Story beginnings
when = [
    "Once upon a time",
    "Many years ago",
    "On a beautiful summer evening",
    "One unforgettable night",
    "In a world full of mysteries",
    "During the golden days of an ancient kingdom"
]

# Main characters
who = [
    "a brave warrior named Arjun",
    "a beautiful princess named Ananya",
    "a fearless soldier named Vikram",
    "a mysterious traveler named Aditya",
    "a young girl named Meera",
    "a powerful king named Rajendra",
    "two childhood friends named Rahul and Priya"
]

# Story locations
where = [
    "in a beautiful kingdom surrounded by mountains",
    "in a peaceful village near a flowing river",
    "inside a mysterious forest filled with secrets",
    "in a crowded city full of dreams",
    "near an ancient palace hiding a dark secret",
    "on a beautiful island far away from civilization"
]

# Main story events
what = [
    "fell deeply in love with someone from a rival kingdom",
    "fought bravely against an army of enemies",
    "discovered a secret that changed their entire life",
    "risked everything to save their loved ones",
    "reunited with a childhood friend after many years",
    "uncovered a dangerous conspiracy against the kingdom",
    "went on a dangerous mission to find a missing treasure",
    "sacrificed personal happiness to protect their family",
    "faced betrayal from their most trusted friend",
    "found the courage to fight for their dreams"
]

# Story endings
ending = [
    "and their love became an inspiration for generations.",
    "and they finally lived together happily ever after.",
    "and peace returned to the kingdom once again.",
    "but their greatest adventure was still waiting for them.",
    "and their friendship became stronger than ever.",
    "and the truth changed everything they believed in.",
    "and their bravery made them unforgettable heroes.",
    "but destiny had one more surprise waiting for them.",
    "and they proved that true love can overcome every obstacle.",
    "and their journey became a legendary story."
]

# Random story generation
story = (
    f"{random.choice(when)}, "
    f"{random.choice(who)} was {random.choice(where)}. "
    f"One day, an unexpected incident changed everything. "
    f"The main character {random.choice(what)}, "
    f"{random.choice(ending)}"
)

# Display the generated story
print("\n" + "-" * 65)
print("                       YOUR STORY")
print("-" * 65)

print(f"\n{story}\n")

print("-" * 65)
print("                    STORY COMPLETED")
print("-" * 65)

print("\nThank you for using Random Story Generator!")
print("Every random choice creates a different world of imagination.")
print("=" * 65)

import random
print("=" * 45)
print("       ROCK, PAPER, SCISSORS GAME")
print("=" * 45)
choices = ["rock", "paper", "scissors"]
player_score = 0
computer_score = 0
winning_score = 3
print("\nGame Rules:")
print("1. Choose Rock, Paper, or Scissors.")
print("2. Rock beats Scissors.")
print("3. Scissors beats Paper.")
print("4. Paper beats Rock.")
print("5. First to win 3 rounds is the champion.")
while player_score < winning_score and computer_score < winning_score:
    print("\n" + "-" * 45)
    print(f"Round {player_score + computer_score + 1}")
    print("-" * 45)
    player = input("Enter your choice: ").strip().lower()
    if player not in choices:
        print("Invalid choice! Please try again.")
        continue
    computer = random.choice(choices)
    print(f"\nYour choice    : {player.title()}")
    print(f"Computer choice: {computer.title()}")
    if player == computer:
        print("\nResult: Round Draw!")
    elif (
        (player == "rock" and computer == "scissors") or
        (player == "paper" and computer == "rock") or
        (player == "scissors" and computer == "paper")
    ):
        print("\nResult: You won this round!")
        player_score += 1
    else:
        print("\nResult: Computer won this round!")
        computer_score += 1
    print("\nCURRENT SCORE")
    print(f"Player   : {player_score}")
    print(f"Computer : {computer_score}")
print("\n" + "=" * 45)
print("             FINAL RESULT")
print("=" * 45)
if player_score == winning_score:
    print("Congratulations! You are the Champion!")
else:
    print("Computer is the Champion! Better luck next time.")
print(f"\nFinal Score: Player {player_score} - Computer {computer_score}")
print("\nThank you for playing!")
print("=" * 45)

'''
import random

print("\n" + "=" * 70)
print("                 THE CINEMATIC STORY GENERATOR")
print("=" * 70)
print("       Love | Action | Romance | Suspense | Thriller")
print("=" * 70)

# Story introduction
introduction = [
    "It was a peaceful night until something unexpected happened.",
    "In a world ruled by power, one man was born to change history.",
    "Everything seemed normal until destiny brought two strangers together.",
    "A forgotten secret from the past was about to change everyone's lives.",
    "In a kingdom filled with mysteries, a new chapter of history was about to begin."
]

# Hero introduction
hero = [
    "Arjun, a fearless young man with an unstoppable attitude",
    "Vikram, a powerful warrior feared by his enemies",
    "Rocky, a man who never bows down to injustice",
    "Deva, a mysterious man with a dangerous past",
    "Aditya, a charming young man with extraordinary courage"
]

hero_entry = [
    "made a grand entry by walking through a crowd of enemies.",
    "arrived on a motorcycle with a powerful background score.",
    "entered the battlefield and challenged everyone with confidence.",
    "appeared unexpectedly and saved innocent people from danger.",
    "walked into the city, making everyone turn their attention towards him."
]

# Heroine introduction
heroine = [
    "Ananya, an intelligent and beautiful young woman",
    "Meera, a kind-hearted girl with big dreams",
    "Priya, a confident woman who believes in true love",
    "Ishita, a talented artist with a mysterious personality",
    "Kavya, a brave woman who never gives up"
]

heroine_entry = [
    "entered his life during an unexpected journey.",
    "met him at a beautiful beach during sunset.",
    "accidentally collided with him at a busy railway station.",
    "challenged him during their very first meeting.",
    "became his unexpected partner in a difficult situation."
]

# Love and romance
love = [
    "and slowly, their friendship turned into beautiful love.",
    "and they discovered that they had feelings for each other.",
    "but their families were against their relationship.",
    "and their love story began with endless arguments and laughter.",
    "and they promised to stand together through every difficulty."
]

# Villain introduction
villain = [
    "Rudra, a ruthless businessman with dangerous ambitions",
    "Bhairav, a powerful enemy controlling the city",
    "Vikrant, a mysterious man hiding a dark secret",
    "Rana, a criminal mastermind feared by everyone",
    "the hero's own trusted friend, who secretly wanted revenge"
]

villain_entry = [
    "revealed his plan to destroy everything the hero loved.",
    "kidnapped an important person to challenge the hero.",
    "declared war against the hero and his entire family.",
    "revealed a shocking secret that nobody expected.",
    "used his power and influence to separate the lovers."
]

# Action sequence
action = [
    "The hero fought against dozens of enemies to protect innocent people.",
    "A thrilling car chase began through the streets of the city.",
    "The hero entered the enemy's headquarters without fear.",
    "A massive battle started between the hero and the villain's army.",
    "The hero risked his life to rescue the people trapped inside the building."
]

# Plot twist
twist = [
    "But the biggest shock was that the villain was actually his childhood friend.",
    "Suddenly, the hero discovered that his entire past was based on a lie.",
    "The person he trusted the most was secretly working for the enemy.",
    "The heroine already knew the villain's secret but had hidden it from everyone.",
    "The real mastermind was someone nobody had ever suspected."
]

# Climax
climax = [
    "In the final battle, the hero faced the villain alone and refused to surrender.",
    "The hero had to choose between saving his love and protecting the entire city.",
    "With courage and determination, the hero defeated the enemy in an unforgettable battle.",
    "The hero exposed the villain's truth in front of the entire world.",
    "In a final emotional moment, the hero sacrificed his victory to save the people he loved."
]

# Story endings
ending = [
    "Finally, love won over hatred, and the couple began a new life together.",
    "The city celebrated the hero as a symbol of courage and justice.",
    "The villain was defeated, and peace returned to the kingdom.",
    "The hero and heroine reunited, proving that true love never gives up.",
    "But just when everyone thought the story was over, a mysterious phone call announced the arrival of a new enemy."
]

# Generate the complete story elements

selected_introduction = random.choice(introduction)
selected_hero = random.choice(hero)
selected_hero_entry = random.choice(hero_entry)
selected_heroine = random.choice(heroine)
selected_heroine_entry = random.choice(heroine_entry)
selected_love = random.choice(love)
selected_villain = random.choice(villain)
selected_villain_entry = random.choice(villain_entry)
selected_action = random.choice(action)
selected_twist = random.choice(twist)
selected_climax = random.choice(climax)
selected_ending = random.choice(ending)

# Display individual story sections

print("\n" + "=" * 70)
print("                       YOUR MOVIE STORY")
print("=" * 70)

print(f"\nINTRODUCTION:\n{selected_introduction}")
print(f"\nHERO ENTRY:\n{selected_hero} {selected_hero_entry}")
print(f"\nHEROINE ENTRY:\n{selected_heroine} {selected_heroine_entry}")
print(f"\nLOVE TRACK:\n{selected_love}")
print(f"\nVILLAIN ENTRY:\n{selected_villain} {selected_villain_entry}")
print(f"\nACTION SEQUENCE:\n{selected_action}")
print(f"\nPLOT TWIST:\n{selected_twist}")
print(f"\nCLIMAX:\n{selected_climax}")
print(f"\nTHE END:\n{selected_ending}")

# Display the complete story as a paragraph

complete_story = (
    f"{selected_introduction} "
    f"{selected_hero} {selected_hero_entry} "
    f"{selected_heroine} {selected_heroine_entry} "
    f"{selected_love} "
    f"Meanwhile, {selected_villain} {selected_villain_entry} "
    f"{selected_action} "
    f"{selected_twist} "
    f"{selected_climax} "
    f"{selected_ending}"
)

print("\n" + "=" * 70)
print("                    COMPLETE MOVIE STORY")
print("=" * 70)

print(f"\n{complete_story}")

print("\n" + "=" * 70)
print("                THE END - THANK YOU!")
print("=" * 70)

