actualprice=int(input("Enter the actual price "))
sellingprice=int(input("Enter the selling price "))
if sellingprice > actualprice:
    print("You are making a profit")
    print("Your profit amount is ", sellingprice-actualprice)
else:
    print("Your are at a loss")
    print("Your loss amount is ",sellingprice-actualprice)