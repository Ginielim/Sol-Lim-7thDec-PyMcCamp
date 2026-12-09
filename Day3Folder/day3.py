# Write all your codes for Day 3 here.
# COMMENT out the previous task before going on to the next task
print("hello from day3")

########################################################################
# Task 1:
# name = input("what is your name?")
# title = input("what is the title?")
# command = input("what is your command?")
# print(name)

# print(title) 

# print(command)

########################################################################
# Task 2:
# name = "Steve" #string var
# num_pens = 15  #integer

# print(name + " bought " + str(num_pens) + " pens ")


########################################################################
# Task 3:
# num1 = input("What is the first number")
# num2 = input("What is the second number")

# print(num1)
# print(num1) 
# print (num1 + "+" + num2 + "=" + str(int(num1) + int(num2)))
########################################################################
# Task 4:
# cost_apples = 5
# num_items = input("how many items are you buying?")
# total_cost = 5 * int(num_items)

# print("The total cost of " +num_items + "apples" + "is $" + str(total_cost))



########################################################################
# Task 5:
# age1 = input("age1")
# age2 = input("age2")
# if age1 > age2:
#     print("age1 is older")
# else:
#     print("age2 is older")




########################################################################
# Task 6:
# real_password = "passme"

# user_input = input("what is the password?")

# if real_password == user_input:
#     print("access granted")

# else:
#     print("access denied")


########################################################################
# Task 7:
# import random

# for i in range (1,100):
#     num = random.randint(1,100)

#     print(num)


########################################################################
# Task 8:
import random
num1 = random.randint(1,100)                                                                                                                                                                                                                                                                                                    
num2 = random.randint(1,100)

sum = num1 + num2

user_input = input(str(num1) + "+" + str(num2) + "= ")
if int(user_input) == sum:
    print ("You are smart")
else:
    print("Go see the principal")   


########################################################################
# Additional exercises: