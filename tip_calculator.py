while True:
    bill = input("How much was the bill? ")
    tip = input("What tip percentage would you like to give? ")
    person_count = input("How many people are you splitting the bill between? ")
    try:
        bill = float(bill)
        tip = float(tip)
        person_count = float(person_count)
        break
    except ValueError:
        print("Please only enter numerical values. ")

print(f"Your tip amount will be £{bill * tip / 100:.2f} making your total bill £{bill + bill * tip / 100:.2f}. Each person owes £{(bill + bill * tip / 100) / person_count:.2f}  ")


