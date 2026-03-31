def calculate_discount(price:float,rate:float)->float:
    """
    calculate final price after applying a discount
    Args:
        price(float):original product prize
        rate(float):Discount Rate as number(eg 20 for 20%)

    Returns:
        final_price(float) final prize after applying discount
    """
    final_price=price-(price*rate/100)
    return final_price

print(calculate_discount(80,29))