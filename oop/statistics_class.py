class Statistics:
    def __init__(self, data):
        self.data = sorted(data)

    def count(self):
        return len(self.data)
    def max(self):
        return self.data[-1]
    def min(self):
        return self.data[0]
    def sum(self):
        return sum(self.data)
    def average(self):
        return self.sum() / self.count()
    
    

ages = [31, 26, 34, 37, 27, 26, 32, 32, 26, 27, 27, 24, 32, 33, 27, 25, 26, 38, 37, 31, 34, 24, 33, 29, 26]
stats = Statistics(ages)
print(stats.count())
print(stats.max())
print(stats.sum())
print(stats.average())

        