

#) Store the snack name as a string.
snack_name = "Chips"


#) Store the price as a float.
price = 1.50
#) Store the quantity as an integer.
quantity = 10

#) Store availability as a Boolean value.
availability = True



#) Display the snack name, price, stock quantity, and availability.
print("Snack Name:", snack_name)
print("Price:", price)
print("Quantity:", quantity)
print("Available:", availability)

#) Use `type()` to show the data type of each variable.
print("Data type of snack_name:", type(snack_name))
print("Data type of price:", type(price))
print("Data type of quantity:", type(quantity))
print("Data type of availability:", type(availability))


print("Total Value:", price * quantity)

#) Multiply price and quantity to find the total value.
total_value = price * quantity
print("Total Value:", total_value)

#) Subtract from the price to show a sale price.
sale_price = price - 0.50
print("Sale Price:", sale_price)

#) Multiply quantity to show double stock.
double_stock = quantity * 2
print("Double Stock:", double_stock)




#) Check if the price is under 2 dollars.
print("Is price under $2?", price < 2)

#) Check if more than 5 snacks are in stock.
print("Is quantity more than 5?", quantity > 5)

#) Check if the price is exactly 1.50.
print("Is price exactly $1.50?", price == 1.50)

#) Check if the snack is available.
print("Is snack available?", availability)

#) Join words to create the shop name.
shop_name = "My Snack Shop"
print("Shop Name:", shop_name)

#) Use `len()` to count letters in the snack name.
print("Length of snack_name:", len(snack_name))

#) Use indexing to print the first letter.
print("First letter of snack_name:", snack_name[0])

#) Swap two values.
snack_name2 = "Cookies"
temp_name = snack_name
snack_name = snack_name2
snack_name2 = temp_name

#) Create two price variables.
price1 = 1.50
price2 = 2.00

#) Print the values before swapping.
print("Before swapping:")
print("Price 1:", price1)
print("Price 2:", price2)

#) Use a temporary variable to swap them.
temp = price1
price1 = price2
price2 = temp

#) Print the values after swapping.
print("After swapping:")
print("Price 1:", price1)
print("Price 2:", price2)
