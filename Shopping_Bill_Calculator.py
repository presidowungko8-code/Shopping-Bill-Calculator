def item_cost(price , quantity) :
    total = (price * quantity)
    return total
total = 0
item_count = 0
discount = 0
amount_to_pay = 0
carts = []

#Main Program
while True :
    print("##############################")
    print("SHOPPING BILL CALCULATOR")
    print("##############################")
    item_name = input("\nEnter Item Name (or 'done' to finish): ")
    if item_name.lower() == "done" :
        break
    price = float(input("Enter Item Cost: "))
    quantity = float(input("Enter Item Quantity: "))
    cost = item_cost(price , quantity)
    total = total + cost
    item_count = item_count + 1
    if total > 1000 :
        discount = total * 0.05
    else :
        discount = 0
    amount_to_pay = total - discount
    carts.append(item_name +": $LRD" + str(cost))
    print("Item Recorded Sucessfully!")

    ## Reciept
print("=======================================")
print("RECIEPT")
print("=======================================")
print("\nTotal: " , total , "$LRD")
print("Item Count: " , item_count)
if len(carts) == 0 : 
    print("No item added to cart")
else :
    print("==========Item(s) added to cart==========")
    for cart in carts :
        print(cart)   
print("Discount: $LRD" , discount)
print("Amount To Pay: $LRD" , amount_to_pay)
print("\nTHANK YOU FOR SHOPPING WITH US")
print("PRESIDO SHOPPING MALL")

    
    



