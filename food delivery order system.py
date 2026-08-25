menu = {"Pizza":250, "Burger":150, "Pasta":200}
cart = {"Pizza":2, "Burger":1}

subtotal = sum(menu[x]*q for x,q in cart.items())
delivery = 30
discount = subtotal*0.10 if subtotal >= 500 else 0
tax = (subtotal-discount)*0.05

final = subtotal-discount+tax+delivery

print("Subtotal:", subtotal)
print("Discount:", discount)
print("Tax:", tax)
print("Delivery:", delivery)
print("Final Bill:", round(final,2))