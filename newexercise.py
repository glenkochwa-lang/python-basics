class Phone:
    def __init__(self):
        self.battery = 20

    def use(self):
        if self.battery > 0:
            self.battery -= 10
        else:
            print("Phone is off")

    def charge(self):
        if self.battery < 100:
            self.battery += 20
            if self.battery > 100:
                self.battery = 100

    def status(self):
        print("Battery:", self.battery, "%")

p = Phone()
p.use()
p.use()
p.use()
p.charge()
p.status()

