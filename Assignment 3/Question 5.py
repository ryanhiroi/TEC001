def check_login():
    attempts = 0
    while attempts < 5:
        username = input("Username: ")
        password = input("Password: ")
        if username == "python" and password == "rules":
            print("Welcome")
            return
        attempts += 1
    print("Access denied")


check_login()
