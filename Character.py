class Character:

    # Sets up a new character with its starting values
    def __init__(self, name, role, attack_power):
        self.name = name
        self.role = role
        self.attack_power = attack_power

        # Keep attack power between 1 and 50
        if self.attack_power < 1:
            self.attack_power = 1
        if self.attack_power > 50:
            self.attack_power = 50

        self.health = 100
        self.potions = 2

    # Prints all five attributes on one line
    def show_info(self):
        print(self.name + " | " + self.role.capitalize() + " | Health " + str(self.health) + "/100 | Attack " + str(self.attack_power) + " | Potions " + str(self.potions))

    # Attacks another character. target is another Character object,
    # so changing target.health only changes that character's health
    def attack(self, target):
        if self.health == 0:
            print(self.name + " is knocked out and cannot attack.")
        elif target.health == 0:
            print(target.name + " is already knocked out and cannot be attacked.")
        else:
            target.health = target.health - self.attack_power
            if target.health < 0:
                target.health = 0

            print(self.name + " attacks " + target.name + " for " + str(self.attack_power) + " damage.")
            print(target.name + " has " + str(target.health) + "/100 health remaining.")

            if target.health == 0:
                print(target.name + " was knocked out!")

    # Uses one potion to restore 25 health
    def use_potion(self):
        if self.health == 0:
            print(self.name + " is knocked out and cannot use a potion.")
        elif self.health == 100:
            print(self.name + " already has full health.")
        elif self.potions == 0:
            print(self.name + " is out of potions.")
        else:
            self.potions = self.potions - 1
            self.health = self.health + 25
            if self.health > 100:
                self.health = 100
            print(self.name + " now has " + str(self.health) + "/100 health and " + str(self.potions) + " potion(s) left.")

    # Raises attack power by 5, up to 50
    def train(self):
        if self.health == 0:
            print(self.name + " needs to rest before training.")
        else:
            self.attack_power = self.attack_power + 5
            if self.attack_power > 50:
                self.attack_power = 50
            print(self.name + "'s attack power is now " + str(self.attack_power) + ".")

    # Restores 30 health, up to 100
    def rest(self):
        self.health = self.health + 30
        if self.health > 100:
            self.health = 100
        print(self.name + " rested and now has " + str(self.health) + "/100 health.")

    # Changes the name if it is not blank
    def change_name(self, new_name):
        new_name = new_name.strip()
        if new_name == "":
            print("Error: the name cannot be blank.")
            return False
        self.name = new_name
        return True

    # Changes the role if it is warrior, mage, or archer
    def change_role(self, new_role):
        new_role = new_role.strip().lower()
        if new_role == "warrior" or new_role == "mage" or new_role == "archer":
            self.role = new_role
            return True
        print("Error: role must be warrior, mage, or archer.")
        return False

    # Changes attack power if it is a whole number from 1 to 50
    def change_attack_power(self, new_power):
        if isinstance(new_power, int) and new_power >= 1 and new_power <= 50:
            self.attack_power = new_power
            return True
        print("Error: attack power must be a whole number from 1 to 50.")
        return False