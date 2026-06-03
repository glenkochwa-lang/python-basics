def add_Num(num1, num2):
    result = num1 + num2
    print('The sum of the numbers is ',result)

a = int(input("Enter a number: "))
b =int(input("Enter second value: "))
add_Num(a, b)

def max_numbers(num1,num2, num3):
    if num1 > num2 and num1 > num3:
        print(f"The largest number is{num1}")
    elif num2 > num3:
        print(f"The largest number is {num2}")
    else:
        print(f"The largest number is {num3}")

a = int(input("Enter value a: "))
b = int(input("Enter value b: "))
c = int(input("Enter value c: "))
max_numbers(a,b,c)

def sum_list(*numbers):
    sum = 1
    for i in numbers:
        sum *= i
    print(sum)

sum_list(1,2,3,4,5)

