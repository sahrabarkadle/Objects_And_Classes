import os
folder = os.path.dirname(os.path.abspath(__file__))
print(folder)
print(os.listdir(folder))

from Character import Character

# Create the three characters and store them in a list
nova = Character("Nova", "warrior", 20)
ember = Character("Ember", "mage", 25)
ash = Character("Ash", "archer", 15)

characters = [nova, ember, ash]

# Shows the character list and returns the chosen character
def choose_character(message):
    print()
    for i in range(len(characters)):
        print(str(i + 1) + ". " + characters[i].name)

    choice = input(message)

    # Check the selection before turning it into a number
    if choice == "1" or choice == "2" or choice == "3":
        # Subtract 1 because the menu starts at 1 but list indexes start at 0
        return characters[int(choice) - 1]

    print("Error: invalid character number.")
    return None

# Handles the profile-editing menu for one character
def edit_profile(character):
    print("EDIT CHARACTER PROFILE")
    print("1. Change name")
    print("2. Change role")
    print("3. Change attack power")
    print("4. Return to main menu")
    choice = input("Choose an option: ")

    success = False

    if choice == "1":
        new_name = input("Enter a new name: ")
        success = character.change_name(new_name)
    elif choice == "2":
        new_role = input("Enter a new role: ")
        success = character.change_role(new_role)
    elif choice == "3":
        new_power = input("Enter a new attack power (1-50): ")
        # isdigit() checks that the text is a whole number before using int()
        if new_power.isdigit():
            success = character.change_attack_power(int(new_power))
        else:
            print("Error: please enter a whole number from 1 to 50.")
    elif choice == "4":
        return
    else:
        print("Error: invalid option.")

    # Show the profile only if the edit worked
    if success:
        character.show_info()

# Main menu: repeats until the player chooses to exit
running = True

while running:
    print("ADVENTURE ARENA")
    print("1. View all characters")
    print("2. Attack another character")
    print("3. Use a potion")
    print("4. Train a character")
    print("5. Rest a character")
    print("6. Edit a character's profile")
    print("7. Exit")
    option = input("Choose an option: ")

    if option == "1":
        for character in characters:
            character.show_info()

    elif option == "2":
        attacker = choose_character("Choose an attacker: ")
        if attacker != None:
            target = choose_character("Choose a target: ")
            if target != None:
                if attacker == target:
                    print("Error: a character cannot attack themselves.")
                else:
                    attacker.attack(target)

    elif option == "3" or option == "4" or option == "5" or option == "6":
        character = choose_character("Choose a character: ")
        if character != None:
            if option == "3":
                character.use_potion()
            elif option == "4":
                character.train()
            elif option == "5":
                character.rest()
            else:
                edit_profile(character)

    elif option == "7":
        print("Goodbye!")
        running = False

    else:
        print("Error: invalid menu choice.")

# REFLECTION ANSWERS
# 1. The name of my class is Character and the three variables that refer to objects created from it are nova, ember, and ash.
# 2. In nova.attack(ember), nova is self and ember is target.
# 3. Each object has its own health. Attacking Ember only changes ember.health, not ash.health.
# 4. The health would be -15, but the code sets it to 0, so the character is knocked out.
# 5. change_name() changes the name attribute inside the object. The menu prints that attribute, not the variable name, so it shows Blaze even though the variable is still nova.