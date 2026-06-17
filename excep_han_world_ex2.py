while True:
    try:
        username = input("enter username:")
        password = input("enter passward:")

        if username != "admin":
            raise Exception("user not found")
        
        if password != "1234":
            raise Exception("incorrect password")
        
        print("login successful!")
        break

    except Exception as e:
        print("error:", e)
        print("please try again.\n")

    finally:
        print("login attempt completed.\n")