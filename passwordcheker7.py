password = input("Enter your password: ")

if  (password.isdigit() ):
    print("Password must contain at least one number.")
elif (password.isalpha() ):
    print("Password must contain at least one alphabet letter.")
elif (password.isupper()) :
    print("Password must contain at least one uppercase letter.")
elif (password.islower()) :
    print("Password must contain at least one lowercase letter.")
else:
    print("Password is strong enough!")