print("Arithmetic operations calculator\n By Karl_Noot")
print("If you want to add, please enter the letter A ")
print('If you want to subtract, please enter the letter S')
print("If you want to multiply, please enter the letter M")
print("If you want to divide, please enter the letter D")
desicion = input()

print("Enter the first value")

value_one= float(input())

print("Enter the second value")

value_two = float(input())

#Add
if desicion.lower() == "a":
    result_a = value_one + value_two
    print(f"The result is {result_a}")

#Subtract
if desicion.lower() == "s":
    result_s = value_one - value_two
    print(f"The result is {result_s}")

#Multiply
if desicion.lower() == "m":
    result_m = value_one * value_two
    print(f"The result is {result_m}")

#Divide
if desicion.lower() == "d":
    result_d = value_one / value_two
    print(f"The result is {result_d}")