tuple_list=[(1,2,3),(4,5),(6,7,8,9)]
k=int(input("Enter the index k: "))

product=1
for tup in tuple_list:
    if k<len(tup):
        product=product*tup[k]
    else:
        print("Invalid k value")
        break