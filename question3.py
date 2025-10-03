# Pet age calculator
try:
    print("1. dog\n2. Cat\n3. Bird\n4. Hamster")
    pet = int(input("Select pet type: "))
    human_age = int(input("Enter pet age in human years: "))

    if pet == 1:
        pet = "Dog"
        if human_age == 1:
            pet_age = 12
        elif human_age == 2:
            pet_age = 24
        elif human_age > 2:
            pet_age = ((human_age - 2) * 4) + 24
    elif pet == 2:
        pet = "Cat"
        if human_age == 1:
            pet_age = 12
        elif human_age == 2:
            pet_age = 24
        elif human_age > 2:
            pet_age = ((human_age - 2) * 4) + 24
    elif pet == 3:
        pet = "Bird"
        pet_age = human_age * 9
    elif pet == 4:
        pet = "Hamster"
        pet_age = human_age * 25
    elif pet <= 0 or pet >4:
        print("Please enter a number (1-4)")

    print(f"== PET AGE CONVERSION ==\nPet Type: {pet}\nHuman Age: {human_age} years\nPet Age: {pet_age} pet years")
    print(f"\n\nFun Fact: Your {pet} is like a {pet_age} year old human!")
except Exception as e:
    print("Error:", e)
    