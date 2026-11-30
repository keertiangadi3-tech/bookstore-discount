def calculate_bill(quantity, price):
    total = quantity * price
    if quantity >= 10:
        discount = total * 0.10
    elif quantity >= 5:
        discount = total * 0.05
    else:
        discount = 0
    final_amount = total - discount
    return total, discount, final_amount
def main():
    quantity = int(input("Enter number of books: "))
    price = float(input("Enter price per book: "))
    total, discount, final_amount = calculate_bill(quantity, price)
    print("Total Amount:", total)
    print("Discount:", discount)
    print("Final Payable Amount:", final_amount)
if __name__ == "__main__":
    main()