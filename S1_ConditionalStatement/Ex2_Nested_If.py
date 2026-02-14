amount = int(input("Order amount"))

if amount >= 500:
    print("No Delivery charges:")
    if amount>= 2000:
        print("Additional 10% discount")
    else :
        print("No additional discount")
else:
    print("Rs30 delivery charges applicable")
