#value vs referance

original_prices = [100, 200, 300]

discounted_price = original_prices.copy()
discounted_price.append(400)

print(discounted_price)
print(original_prices)