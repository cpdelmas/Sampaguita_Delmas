# CAHLEIN LOUISE P. DELMAS
# 8 - SAMPAGUITA
# USERNAME VALIDATOR

user = input("Enter username: ")

if 5 <= len(user) <= 10 and user.isalnum():
    print("Valid username.")
else:
    print("Invalid username.")