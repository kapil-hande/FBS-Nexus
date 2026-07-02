try:
    def palindrome(num):
    
        temp = num 
        rev = 0

        while temp > 0:
            last_digit = temp % 10
            rev = rev * 10 + last_digit     # update the value
            temp = temp // 10

        if num == rev:
            return True
        else:
            return False

   
    num = int(input("Enter the number."))
    print(palindrome(num))

except Exception as e:
    print("error",e)

else:
    print("program execute sucessfully.")

finally:
    print("Program End.")    

    