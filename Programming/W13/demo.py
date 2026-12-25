def quote(price, qty):
    subtotal = price * qty
    return subtotal + 20

print(quote(35, 3))
print(quote(50, 3))
