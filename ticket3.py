purchaseAmount = float(input("Enter purchase amount: "))
hasCoupon = input("Do you have a coupon? (yes/no): ").lower() == "yes"

discount = 0

match True:
    case _ if purchaseAmount > 100:
        discount = 0.20
    case _ if purchaseAmount > 50:
        discount = 0.10
    case _:
        discount = 0


if hasCoupon:
    discount += 0.05  

finalPrice = purchaseAmount * (1 - discount)

print("Final price:", finalPrice)
