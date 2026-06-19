#if statements

is_male = False
is_tall = True
if is_male or is_tall:
    print("You are a male or tall or both ")
elif is_male and not(is_tall):
    print("You are a short male")
elif not(is_male) and is_tall:
    print("you are tall but you are not male")
else:
    print("you are not a male nor tall")

#comparison operators(>, <, >=, <=, ==)
def max(num1, num2, num3):
    if num1 >= num2 and num1 >=num3:
        return num1
    elif num2 >= num1 and num2 >= num3:
        return num2
    else:
        return num3
    
print(max(300,400,500))