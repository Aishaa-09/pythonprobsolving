n= input("Enter a 4 digit number:")
if len(n) != 4 or not n.isdigit():
    print("Invalid input. Please enter a 4 digit number.")

else:
    increasing = True
    decreasing = True
    for i in range(3):
        if(n[i] >= n[i+1]):
            increasing = False
        if(n[i] <= n[i+1]):
            decreasing = False

    if increasing:
        print("Fancy number is True")
    elif decreasing:
        print("Fancy number is True")
    else:
        print("Fancy number is False") 