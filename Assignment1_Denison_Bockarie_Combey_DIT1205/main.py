print(">>>>>>>>>> SALES CALCULATOR >>>>>>>>>>")

while True:
    product = (input("product name: "))
    if product == "stop":
        break

    Product = int(input("Enter Product number: "))
    quantity = int(input("Enter quantity sold: "))
    price = float(input("Enter price: "))

    total = quantity * price

    print("========= ️⚜️️⚜️ SALES RECORD  ⚜️⚜️=========")
    print("product name: ", product)
    print("Product number: ", Product)
    print("quantity: ", quantity)
    print("total sold: ", total)

    if total >= 1000:
        print("status: ==========📈HIGH SALES📈==========")
    elif total >= 500:
        print("status: ==========📊MEDIUM SALES📊==========")
    else:
        print("status: ==========📉LOW SALES📉=========")

"
