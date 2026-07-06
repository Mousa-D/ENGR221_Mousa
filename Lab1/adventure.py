"""
Name: Mousa Almajdoubeh
Last updated: Jun 21
Description: My adventure story python code
"""

def adventure():
    """ This function runs one session of a choose your own adventure.
        Arguments: None
        Returns: None (Printed text is not returned)
    """

    print()

    print("Welcome, worthy adventurer, to The Swamp,")
    print("home to Ally the Golden Gator and sourdough bread!")

    print()

    player_name, player_class = create_player()

    print()
    
    if player_class == "Warrior":
        health = 100
        mana = 50
        print("A brave warrior, ready to confront any challenge.")
    elif player_class == "Mage":
        health = 50
        mana = 100
        print("A cunning mage, capable of outwitting the strongest foe.")
   
    print()

    print("Here are your beginning stats:")
    print("Health: {}".format(health))
    print("Mana: {}".format(mana))

    print()

    print(player_name, "your quest is to rescue Ally from the Spartans")
    print("who hold her captive.")
    print("Let us begin...")

    print()

    print("You stand at a crossroads, and you have two options.")
    print("Do you want to (1) search for a weapon or (2) go fight the enemy right away?")
    choice = input("Enter 1 or 2 ")

    if choice == "1":
        print("You search hard, and you found a sword and armor. You gained strength and improved your combat skills.")
        health += 15
        mana += 5

    elif choice == "2":
        print("You march off to face the enemy immediately.")
        health -= 10
        mana += 15

    else:
        print("Uncertain, you hesitate and lose time.")
        health -= 20
        mana -= 20

    print()
    print("Your current stats are:")
    print("Health: {}".format(health))
    print("Mana: {}".format(mana))
    print()

    print("The enemy surprises you while you are moving forward!")
    fight_choice = input("Do you (a) fight or (b) run and hide? ")

    if fight_choice == "a":
        print("You fought bravely and survived with very low health.")
        health = 1
        print("Health: {}".format(health))
        print("You defeated the enemy and rescued Ally!")
        return 1

    elif fight_choice == "b":
        print("The enemy followed you and found you. " \
        "You are now dead.")
        return 1

    else:
        print("You froze and could not decide. The enemy defeated you.")
        return 1


def create_player():
    """ Prompts the user for their name and class.
        Arguments: None
        Returns:
            - player_name (string): Name of the player
            - player_class (string): Class of the player
    """

    player_name = input("Before we begin, what should I call you? ")
    player_class = input("What is your specialty? [Warrior / Mage] ")

    while player_class != "Warrior" and player_class != "Mage":
        print("Invalid specialty. Please choose Warrior or Mage.")
        player_class = input("What is your specialty? [Warrior / Mage] ")

    return player_name, player_class

if __name__ == "__main__":
    win = 0
    while win == 0:
        win = adventure()
