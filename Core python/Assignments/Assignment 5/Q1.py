user_id="kapil_hande"
set_password=1234

attempts=3
while attempts>0:
    enter_user_id=input("Enter your user id: ")
    enter_password=int(input("Enter your password: "))

    if user_id==enter_user_id and set_password==enter_password:
        print("login sucessful..!")
    else:
        attempts=attempts-1
        print("incorrect user id and password")
        if attempts>0:
            print(f"remaining attempts is: {attempts}")
        else:
            print(f"account locked. program terminated.")

