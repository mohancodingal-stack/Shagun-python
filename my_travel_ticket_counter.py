passenger_name = "Shagun"
destination = "New York"
ticket_price = 350
number_of_tickets = 2
is_available = True

print(f"Passenger Name: {passenger_name}")
print(f"Destination: {destination}")
print(f"Ticket Price: ${ticket_price}")
print(f"Number of Tickets: {number_of_tickets}")
print(f"Is Available: {is_available}")

total_cost = ticket_price * number_of_tickets

print(f"\nTotal Cost: ${total_cost}")
print("Discount:", 50)
print("Final Cost Rs", total_cost - (50))

print("Ticket Price After Discount:", total_cost - (50))
print("Final Cost Rs", total_cost - (50))
print("Double Ticket Price:" , ticket_price * 2)


