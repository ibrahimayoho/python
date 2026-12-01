a = 100
b = 99.5
c = "Sales Report"
d = [12000, 0, 8500, 15000, -200, 9800]
e = {"product": "laptop", "price": 50000}
f = {100, 200, 300}
g = (10, 20, 30)

print(a, type(a))
print(b, type(b))
print(c, type(c))
print(d, type(d))
print(e, type(e))
print(f, type(f))
print(g, type(g))

sales = [12000, 0, 8500, 15000, -200, 9800]
total = 0
target = 30000

for X in sales:
    print(X)

for X in sales:
    if X <= 0:
        print("Skipped invalid value:", X)
        continue
    
    total = total + X
    print("current sale:", X)
    print("Running Total:", total)
    
    if total > target:
        print("Target exceeded! stopping loop.")
        break

if total > target:
    print("target reached. Stopped at", total)
elif total == target:
    print("target exactly reached at", total)
else:
    print("target not reached. stopped at", total)