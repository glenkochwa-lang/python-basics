scores = [12,23,56,76,12,23,89,48]
uniques = set(scores)
score = list(uniques)
#score = sorted(list(uniques), reverse=True)
score.sort()
score.reverse()
print(score[1])
def multiply(*items):
    multiply_items = 1
    for i in items:
        multiply_items *= i
    return multiply_items
print(multiply(1,2,3))
tuple = [(2,5),(1,2),(4,4),(2,3),(2,1)]
print(tuple[-1])
copy_list = [12,46,1,3,4,6]
print(copy_list)
set = copy_list.copy()
print(set)
n = 3
words = input("Enter some words separated by space: ")
split = words.split(" ")
for i in split:
    if len(i) > n:
        print(i)
        

