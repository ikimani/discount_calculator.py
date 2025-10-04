def calculate_discount(price, discount_percent):
    """
    Calculates the final price after applying a discount.
    
    If the discount is 20% or higher, apply it.
    Otherwise, return the original price.
    """
    if discount_percent >= 20:
        discount_amount = (discount_percent / 100) * price
        return price - discount_amount
    else:
        return price


# ---- Main Program ----
# Prompt the user for inputs
price = float(input("Enter the original price of the item: "))
discount = float(input("Enter the discount percentage: "))

# Use the function to calculate the final price
final_price = calculate_discount(price, discount)

# Output results
if discount >= 20:
    print(f"Discount applied! Final price: ${final_price:.2f}")
else:
    print(f"No discount applied. Final price: ${final_price:.2f}")
