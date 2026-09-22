# CAHLEIN LOUISE P. DELMAS
# 8 - SAMPAGUITA
# STUDENT AGE VALIDATOR

age = input("Enter your age: ")

if age.isdigit():
    age = int(age)

    if 12 <= age <= 18:
        print("Valid age.")
    else:
        print("Invalid age. Age must be from 12 to 18")

else:
    print("Invalid input. Please enter a whole number.")
