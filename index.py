# Function to calculate discount
def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price

# Get user input
try:
    price = float(input("Enter the original price of the item: "))
    discount_percent = float(input("Enter the discount percentage: "))

    # Calculate the final price
    final_price = calculate_discount(price, discount_percent)

    # Display the result
    if final_price < price:
        print(f"Discount applied! Final price: R{final_price:.2f}")
    else:
        print(f"No discount applied. Final price: R{price:.2f}")

except ValueError:
    print("Please enter valid numeric values for price and discount.")