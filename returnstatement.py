#retrun statement

#doing without return statemmet
#o/p shows "NONE"
def cube(num):
    num*num*num

print(cube(3))

#doing with retrun statment
#o/p shows cube of number
def cube(num):
    return num*num*num

print(cube(3))
print(cube(5)) 