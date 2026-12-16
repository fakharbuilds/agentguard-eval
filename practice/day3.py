def margin(sell_price, cost):
    return sell_price - cost

print("Dev margin:", margin(4800, 3200))
print("QA margin:", margin(3600, 2400))
