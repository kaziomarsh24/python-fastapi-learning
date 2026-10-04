#function & type hinting
def calculate_discount(price: float, discount_percent: int) -> float:
    return price - (price * discount_percent / 100)

print(f"The final price after discount is: {calculate_discount(1000, 20)}")



# #function
# def greet_user(name):
#     return (f"Hello, {name}")

# print(greet_user("Kazi"))

# #type hint
# def add_num(a: int, b: int) -> int:
#     return a+b
# print (add_num(4,6))

# # lambda function
# multiply = lambda x,y : x*y
# print (multiply(3,4))