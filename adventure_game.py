
#Explorer that is searching for a legendary treasure in a mystical forest.
def game_intro():
    print("Welcome to the Adventure Game!")
    print("You are an explorer searching for a legendary treasure in a mystical forest.")
    print("Your choices will determine your fate. Choose wisely!")
    print("Let's begin!")

def choose_path():
    print("\n You come to a fork in the road.")
    print("Do you want to go left towards the dark cave or right towards the clear path in the forest.")
    choice = input("Type 'left' or 'right' :").strip().lower()
    if choice == 'left':
        dark_cave()
    elif choice == 'right':
        clear_path()
    else:
        print("Invalid choice. Please try again")
        choose_path()

def dark_cave():
    print("You find yourself in a Dark Cave")
    print("It's dark and eerie. You hear strange noises.")
    print("Do you want to explore deeper into the cave or turn back?")
    choice = input("Type 'explore' to go deeper or 'back' to turn around:").strip().lower()
    if choice == 'explore':
        print("You bravely venture deeper into the cave and discover a hidden treasure chest!")
        print("Congratulations! You found the legendary treasure!")
    elif choice == 'back':
        print("You safely return to the fork in the road")
        choose_path()
    else:
        print("Invalid choice. Please try again.")
        dark_cave()

def clear_path():
    print("You find yourself in a Clear Path")
    print("The sun is shining and the birds are singing.")
    print("Do you want to follow the path or take a shortcut through the bushes?")
    choice = input("Type 'follow' to continue on the path or 'shortcut' to go through the bushes.")
    if choice == 'follow':
        print(" You follow the path and come across a beautiful warterfall.")
        print("You take a moment to enjoy the view, but then decide to head back to the fork in waterfall.")
        choose_path()
    elif choice == 'shortcut':
        print("You take a shortcut through the bushes and stumble upon a hidden glade.")
        print("Unfortunately you have failed in your mission.")
    else:
        print("Invalid choice. Please try again.")
        clear_path()

def main():
    game_intro()
    choose_path()
 