class Partner:
    def __init__(self, name, dev_cost):
        self.name = name
        self.dev_cost = dev_cost

    def margin(self, sell_price):
        return sell_price - self.dev_cost

rndsol = Partner("RNDSOL", 2100)
sysvoy = Partner("Sysvoy", 3200)

print(rndsol.name, "margin:", rndsol.margin(3900))
print(sysvoy.name, "margin:", sysvoy.margin(3900))
