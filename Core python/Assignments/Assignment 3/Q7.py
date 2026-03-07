# 7. Write a program to check if user has entered correct userid and password.

user_id="kapil-hande"

password=1234

input_id=(input("Enter a user id : "))
input_password=int(input("Enter a user password : "))

if (user_id == input_id and password == input_password):
    print("login Sucessful..!")
else:
    print("login Failed..!")