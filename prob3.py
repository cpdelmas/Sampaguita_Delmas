# CAHLEIN LOUISE P. DELMAS
# 8 - SAMPAGUITA
# SCHOOL GRADE LEVEL VALIDATOR

valid_grade = [7,8,9,10,11,12]

grade = input("Enter your grade level: ")

if grade.isdigit():
    grade = int(grade)

    if grade in valid_grade:
        print("Valid grade level.")

    else:
        print("Invalid grade level.")

else:
    print("Invalid input. Please enter a whole number.")