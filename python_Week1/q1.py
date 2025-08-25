

def Calculate_product():
    
    num1 = int(input("Enter the first integer: "))
    num2 = int(input("Enter the second integer: "))

    
    product = num1 * num2

   
    if product <= 5000:
        result = num1 + num2
        print(f"The product is {product} which is ≤ 5000. Returning the sum: {result}")
    else:
        result = product
        print(f"The product is {product} which is > 5000. Returning the product.")


Calculate_product()
