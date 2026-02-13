d = eval(input("Enter dictionary: "))
s = input("Sort by (product/price): ").lower()

if s == "product":
    print(dict(sorted(d.items())))
elif s == "price":
    print(dict(sorted(d.items(), key=lambda x: x[1])))
else:
    print("Invalid option")
