print("Welcome to my new calculator!")
while True:
    user_input1 = input("What's your first number?")
    user_process = input("what is your process?  [ * , + , / , - ]")
    user_input2 = input("What's is your second number?")
    user_input1 = int(user_input1)
    user_input2 = int(user_input2)
    if user_process == "+":
        output = user_input1  +  user_input2 
        print(f"Your output is {output} ")
    elif user_process == "*":
        output = user_input1  *  user_input2
        print(f"Your output is {output} ")
    elif user_process == "/":
        output = user_input1  /  user_input2
        print(f"Your output is {output} ")
    elif user_process == "-":
        output = user_input1  -  user_input2
        print(f"Your output is {output} ")
    else: 
        print("This isn't a process please choose from [ * , + , / , - ]")