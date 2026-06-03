ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]
n = len(ages)
ages.sort()
print(ages)
def mean(num):
    ssum = 0
    for i in ages:
        ssum += i
    return ssum / n
print(mean(ages))
        
    