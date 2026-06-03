numbers = input("Enter numbers separated by space: ")
number = numbers.split(" ")
if number.count(19)== 2 or number.count(2)>= 3:
    print("True")
else:
    print("False")

list = input("Enter numbers separated by a space: ")
new_list = list.split(" ")
print(new_list)
if len(new_list) == 8 and new_list.count(new_list[4]) ==  3:
    print("True")
else:
    print("False")
letters = input("Enter some letters separated by space: ")
letter_spaced = letters.remove()
