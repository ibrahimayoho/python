prices = [500, 1200, 800, 2500, 300]

def apply_discount(price, discount=10):
    return price - (price * discount / 100)

print("discount 10%:", apply_discount(1000))
print("discount 25%:", apply_discount(1000, 25))

def total(*args):
    return sum(args)

print("Total:", total(5,10,15))

def describe(**Kwargs):
    for key, value in Kwargs.items():
        print(key, ":", value)

print("\nDescription:")        
describe(name="Laptop", price=50000, brand="Dell")


above_1000 = [price for price in prices if price > 1000]

print("\nAbove 1000:", above_1000)

with_gst = list(map(lambda price: round(price * 1.18, 2), prices))
print("with GST:", with_gst)

below_1000 = list(filter(lambda price: price < 1000, prices))
print("Below 1000:", below_1000)