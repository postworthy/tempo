def put(cart, sku, q):
    if q <= 0:
        cart.pop(sku, None)
        return
    cart[sku] = q
