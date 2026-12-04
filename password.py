def valid_password():
    password = input("Please Enter a Valid Password: ")

    while len(password) <= 6 or not any(char.isdigit() for char in password):
        if len(password) <= 6:
            print(f"password needs to be more than 6 characters")
        if not any(char.isdigit() for char in password):
            print(f"password needs to contain at least 1 number")
        password = input("Please Enter a Valid Password: ")

    return f"{password} is Valid"

print(valid_password())