# ====================================
# My TRAVEL TICKET COUNTER
# ====================================


passenger_name = "Ahnaf" 
destination = "Dhaka"
ticket_price = 855.65
number_of_tickets = 4
is_available = True


print("Passenger Name : ", passenger_name)
print("Destination : ", destination)
print("Ticket Price : BDT", ticket_price)
print("Number of Tickets : ", number_of_tickets)
print("Tickets Available? ", is_available)




total_cost = ticket_price * number_of_tickets
discount = total_cost * 15/100
final_cost = total_cost - discount


print("\nTotal Costs : BDT", total_cost)
print("Discount : BDT", discount)
print("Final Cost : BDT", final_cost)

print("Double Ticket Price : BDT", ticket_price * 2)
print("Ticket Price After BDT50 Increase : BDt", ticket_price + 50)
print("Half Ticket Price : BDT", ticket_price / 2)


print("\nIs ticket price under BDT1000?", ticket_price < 1000)
print("Are more than 2 tickets booked?", number_of_tickets > 2)
print("Is Destination Dhaka?", destination == "Dhaka")
print("Is final cost more than BDT2000?", final_cost > 2000)

travel_message = passenger_name + " is travelling to " + destination + "."
print("\nTravel Message : ", travel_message)
 
print("Destination in uppercase:", destination.upper())
print("Passenger name in lowercase:", passenger_name.lower())
print("First letter of destination:", destination[0])
print("Length of passenger name:", len(passenger_name))


morning_ticket_price = 755
evening_ticket_price = 977

print("\nBefore Swapping : ")
print("Morning Ticket Price : BDT", morning_ticket_price)
print("Evening Ticket Price : BDT", evening_ticket_price)



# FINAL SUMMARY

print("\n====================================")
print("TRAVEL TICKET SUMMARY")
print("======================================")
print("Passenger : ", passenger_name)
print("Destination : ", destination)
print("Tickets Booked : ", number_of_tickets)
print("Final Amount to Pay: Rs", final_cost)
print("Booking Confirmed?", is_available)


