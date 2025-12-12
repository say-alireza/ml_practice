Goods = {
    "milk": 2.5,
    "bread": 1.8,
    "rice": 4.2,
    "pasta": 3.1,
    "eggs": 3.6,
    "cheese": 5.9,
    "butter": 4.4,
    "yogurt": 2.0,
    "apple": 2.1,
    "banana": 1.9,
    "orange": 2.3,
    "tomato": 1.7,
    "potato": 1.4,
    "onion": 1.2,
    "chicken": 7.4,
    "beef": 11.8,
    "fish": 9.6,
    "sausage": 6.5,
    "oil": 8.2,
    "sugar": 2.6,
    "salt": 0.9,
    "tea": 4.8,
    "coffee": 6.9,
    "cereal": 3.7,
    "chocolate": 2.9,
    "cookies": 2.4,
    "chips": 2.2
}

print ("whats your name?")
name = input()
print(f" Hey dear {name}  how many items you want to buy")
try : 
    number = int(input())
    if number <= 0 :
         print("number of itemes must be larger than zero")
         exit()
except ValueError : 
    print("enter a valid number")
    exit()
total_price = 0
for i in range(number):
    print("enter the product you want to purchase")
    product = input().lower()
    if product in Goods:
            total_price += Goods[product]
    else : 
        print(f"sorry we does not have the {product} that you wanted")

print(f"the final price is  {total_price}")