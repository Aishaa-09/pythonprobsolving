s=input("Enter a string \n")
articles=["a","an","the", "A","An","The"]
words=s.split()
result=[]

for i in words:
    if (i.lower() not in articles and i.upper() not in articles):
        result.append(i)
        
new_string=" ".join(result)
print("String after removing articles is ", new_string)