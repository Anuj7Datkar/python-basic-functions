print("ANUJ is my name ,my age is 19")
print(69)
print(25+35)

str1 = "1st string\n"
str2 = "2nd string"
print(str1+str2)
print(len(str1))
print(len(str2))
#WAP to check if number entered by the user is even or odd  
num = int(input("Enter the num:"))
if(num % 2 == 0):
    print("num is even")
else:
    print("num is odd")    

#WAP to find the greatest number entered by the user

num1 = int(input("Enter the num1 : "))
num2 = int(input("Enter the num2 : "))
num3 = int(input("Enter the num3 : "))

if(num1>num2 and num1>num3):
    print("num1 is greatest ",num1)
elif(num2>num3):
   print("num2 is greatest",num2)
elif(num1==num2==num3):
    print("all numbers are same",num1)    
else:
    print("num3 is greatest",num3)
#WAP to check if a number is multiple of 7 or not
num = int(input("Enter the num :"))
if(num % 7 == 0):    
    print("num is multiple of 7")
else:   
    print("num is not multiple of 7")    