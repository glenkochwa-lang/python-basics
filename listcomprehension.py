numbers = [x for x in range(11)]
print(numbers)
num = [i * i for i in range(11)]
print(num)
even_numbers = [x for x in range(21) if x %2 ==0]
print(even_numbers)
animals = ['cow', 'dog', 'rat','pig', 'chicken']
animals_upper = [a.upper() for a in animals]
print(animals_upper)
values = [1,2,45,6,77,20,3,56]
greater = [n for n in values if n> 20]
print(greater)

pairs = [(x, x**2) for x in range(1, 6)]
print(pairs)
nums = [3, -2, -9, 5]
new_pair = [0 if x < 0 else x for x in nums ]
print(new_pair)
string = 'programming'
vowels = 'aeiou'
new_list = [ch for ch in string if ch in vowels]
print(new_list)
odd = [ x for x in range(1,16) if x %2 != 0 ]
print(odd)
List=  [1, 2, 3, 4, 5, 6, 7, 8, 9]
strings = [str(x) for x in List]
print(strings)
adds = [x for x in range(100, 1000) if sum(int(d) for d in str(x)) == 10]
#print(adds)

List1 = ["level", "data", "madam", "python", "racecar"]
palindromes = [x for x in List1 if x == x[::-1]]
print(palindromes, end=" ")
