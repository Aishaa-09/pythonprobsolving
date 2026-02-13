number=input("Enter a list of values: ").split()
k=int(input("Enter the threshold\n"))

processed_num=[]
print("The number with freq > k is:")

for num in number:
    if num not in processed_num:
        count=0
        for i in number:
            if i==num:
                count += 1
            if count>k:
                print(f"number{num} : {count} times")
        processed_num.append(num)