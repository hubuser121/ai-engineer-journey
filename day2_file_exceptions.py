# Day 2: File handling + exception handling

# Task 1: Write tickets to a file, then read them back
with open("/tmp/tickets.txt", "w") as f:
    f.write("urgent vpn down\n")
    f.write("password reset required\n")
    f.write("laptop not working\n")

with open("/tmp/tickets.txt", "r") as f:
    print(f.read())

# Task 2: Handle a missing file
try:
    with open('/tmp/old_tickets.txt', 'r') as f:
        print(f.read())
except FileNotFoundError:
    print('No file found')

# Task 3: Handle bad input
try:
    n = int(input("How many tickets? "))
    print("Tickets:", n)
except ValueError:
    print("Enter a number")
