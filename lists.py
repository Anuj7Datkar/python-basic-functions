#lists
lucky_numbers = [2,4,7,3,9,1,6]
friends = ["soham", "raj", "aditya", "sakshi", "sneha", "sreeya"]
print(friends)
print(friends[0])
print(friends[1])
print(friends[2])
print(friends[:3])
print(friends[3:])

#updating
friends[5] = "shreya"
print(friends[5])

#list functions

#1 extending
friends.extend(lucky_numbers)
print(friends)
#2 apppend 
friends.append("sanket")
print(friends)
#3 inserting in between
friends.insert(1,"sankett")
print(friends)
#4 removing elemement
friends.remove("sankett")
print(friends)
#5 pop
friends.pop()
print(friends)
#6 index
print(friends.index("sneha"))
#7 sort
lucky_numbers.sort()
print(lucky_numbers)
#8 clearing list
friends.clear()
print(friends)
