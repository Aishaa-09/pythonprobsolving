n=int(input("Enter thr number of stairs:"))
def count_ways(n): 
    if n==0 or n==1: 
        return 1
    else:
        return count_ways(n-1) + count_ways(n-2) 
    
print(count_ways(n))