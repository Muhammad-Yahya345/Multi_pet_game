from pet_game import Pet

def show_menu(pet_names):
    print("\nWhich pet do you want to interact with?")
    for idx, pet in enumerate(pet_names):
        print(f"{idx + 1}. {pet}")
    print(f"{len(pet_names) + 1}. Exit")

def action_menu():
    print("\nWhat would you like to do?")
    print("1. Feed")
    print("2. Play")
    print("3. Rest")
    print("4. Show Status")
    print("5. Back to Pet List")

def main():
    print(" Welcome to the Multi-Pet Game!")
    num_pets = int(input("How many pets do you want to have? "))

    pets = []
    pet_names = []

    for i in range(num_pets):
        print(f"\nCreating pet #{i+1}")
        name = input("Enter pet name: ")
        species = input("Enter species: ")
        pet = Pet(name, species)
        pets.append(pet)
        pet_names.append(name)

    while True:
        show_menu(pet_names)
        choice = input("Choose a pet (number): ")

        if not choice.isdigit() or int(choice) < 1 or int(choice) > len(pet_names) + 1:
            print("Invalid choice. Try again.")
            continue

        choice = int(choice)

        if choice == len(pet_names) + 1:
            print("Goodbye! Your pets will miss you! ")
            break

        selected_pet = pets[choice - 1]

        while True:
            action_menu()
            action = input("Choose an action: ")

            if action == '1': 
                selected_pet.feed()
            elif action == '2': 
                selected_pet.play()
            elif action == '3': 
                selected_pet.rest()
            elif action == '4': 
                selected_pet.status()
            elif action == '5': 
                break
            else: 
                print("Invalid action. Try again.")

if __name__ == "__main__":
    main()