seats = [False] * 20
firstclasscost = 75
totalcost = 0

print("select a seat 1-20")
print("seats 1-4 are first class, they cost $75")
print("seats 9-12 are emergency seats")
print("seats 15-20 are normal seats")

while True:
    buy = input("Do you want to buy a seat? yes or no: ").lower()

    if buy == "no":
        break

    if buy != "yes":
        print("please answer yes or no.")
        continue

    seatnum = input("select a seat 1-20: ")
    if not seatnum.isdigit():
        print("thats not a number")
        continue

    seatnum = int(seatnum)

    if seatnum < 1 or seatnum > 20:
        print("seat does not exist")
        continue

    index = seatnum - 1

    if seats[index] == True:
        print("seat already taken")
        continue

    if 9 <= seatnum <= 12:
        confirm = input("This is an emergency seat, do you agree to assist?: ").lower()
        if confirm == "no":
            print("Select a different seat.")
            continue

    if 1 <= seatnum <= 4:
        confirmfee = input("this seat costs $75, would you like to pay?: ").lower()
        if confirmfee != "yes":
            print("Okay, choose a free seat instead.")
            continue
        totalcost += firstclasscost

    seats[index] = True
    print(f"Seat {seatnum} purchased.")

print("seats bought:")

bought = []
for i in range(20):
    if seats[i]:
        bought.append(i + 1)

print(bought)
print("total cost: $", totalcost)