child_ticket = 8 # Under 13
adult_ticket = 12 # Adult (13-64)
senior_ticket = 9 # (65+)

age = int(input("Enter your age: "))
name = input("Enter your name: ")

quantity = int(input("How many tickets? "))

if age < 13:
    price = quantity * child_ticket
    ticket_type = "Child ($8.00 each)"
elif age > 13 and age <= 64:
    price = quantity * adult_ticket
    ticket_type = "Adult ($12.00 each)"
else:
    price = quantity * senior_ticket
    ticket_type = "Senior ($9.00 each)"

print(f"\n== MOVIE TICKET RECEIPT ==\nCustomer: {name}\nTicket Type: {ticket_type}\nQuantity: {quantity}\nTotal Cost: ${float(price)}\nThank you for your purchase!")
