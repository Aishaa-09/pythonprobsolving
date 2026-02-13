s1=input("Enter a string \n")
mid=len(s1)//2
firstHalf=s1[:mid]
secondHalf=s1[mid:]

rev_firstHalf=firstHalf[::-1]
rev_secondHalf=secondHalf[::-1]

print("Reversed string is ", rev_firstHalf+rev_secondHalf)
