import random

# Correct credentials
correct_userid = "kapil-hande"
correct_password = "1234"

# Step 1: Login
userid = input("Enter User ID: ")
password = input("Enter Password: ")

if userid == correct_userid and password == correct_password:
    
    print("Login Successful!")
    
    # Step 2: Generate 4-digit random number
    captcha = random.randint(1000, 9999)
    print("Enter the following number to continue:", captcha)
    
    user_captcha = int(input("Enter the number: "))
    
    # Step 3: Verify captcha
    if user_captcha == captcha:
        print("Verification Successful!")
    else:
        print("Verification Failed! Wrong number entered.")

else:
    print("Invalid User ID or Password")