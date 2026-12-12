# My Snack Shop

# Part 1 - Types of Data
snack_name = "Chips" # str - txt
price      = 1.50 # float - decimal 
quantity   = 10 # int - whole number
is_available = True # bool - True or False

print("Snack : ", snack_name)
print("Price : $", price)
print("In Stock : ", quantity)
print("Available ? ", is_available)

print(type(snack_name))
print(type(price))
print(type(quantity))
print(type(is_available))


# Part -2 - 

total = price * quantity
print("Total value : $", total)
print("Sale price : $" , price - 0.25)
print("Dpuble stock : ", quantity * 2)


#Part - 3 -
print("Is price under $2?" , price <2)
print("More than 5 in stock?", quantity > 5)
print("Is price exactly $1.507?", price == 1.50)


#part 4 -
Shop_name = "Quick" + " " + "Bites"
print("shop name :", Shop_name)
print("Letters in snack name: " , len(snack_name))
print("First letter : ", snack_name[0])


#Part -5 - value swapping
price_a = 1.50
price_b = 3.00

print("before : ", price_a, "and", price_b)

temp  = price_a
price_a = price_b
price_b = temp

print("After :" , price_a, "and" , price_b)

