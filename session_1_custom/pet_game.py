class Pet:
  def __init__(self, name, species):
      self.name = name
      self.species = species
      self.hunger = 5      
      self.energy = 5      
      self.happiness = 5   
      
  def feed(self):
      if self.hunger > 0:
          self.hunger -= 1
          print(f"{self.name} was fed. Hunger is now {self.hunger}.")
      else:
          print(f"{self.name} is already full!")

  def play(self):
      if self.energy > 0:
          self.happiness += 1
          self.energy -= 1
          self.hunger += 1
          print(f"{self.name} played! Happiness: {self.happiness}, Energy: {self.energy}, Hunger: {self.hunger}")
      else:
          print(f"{self.name} is too tired to play.")

  def rest(self):
      if self.energy < 10:
          self.energy += 2
          print(f"{self.name} rested. Energy is now {self.energy}.")
      else:
          print(f"{self.name} is already full of energy!")

  def status(self):
      print(f"\n--- {self.name}'s Status ---")
      print(f"Species: {self.species}")
      print(f"Hunger: {self.hunger}")
      print(f"Energy: {self.energy}")
      print(f"Happiness: {self.happiness}")
      print("-------------------------\n")


def main():
    print("🐾 Welcome to the Pet Game!")
    name = input("Name your pet 1: ")
    species = input("Species: ")
    pet1 = Pet(name, species)

    name2 = input("Name your pet 2: ")
    species2 = input("Species: ")
    pet2 = Pet(name2, species2)

    while True:
        print("\nWhat would you like to do?")
        print("1. Feed")
        print("2. Play")
        print("3. Rest")
        print("4. Show Status")
        print("5. Exit")

        choice = input("Choose: ")

        if choice == '1':
            pet1.feed()  
        elif choice == '2':
            pet1.play()
        elif choice == '3':
            pet1.rest()
        elif choice == '4':
            pet1.status()
        elif choice == '5':
            print(f"Goodbye! {pet1.name} will miss you!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()