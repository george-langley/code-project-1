name = input("What's your name? ")

while True:
    age = input("How old are you? ")
    try:
        age = int(age)
        break
    except ValueError:
        print("Please only enter numerical values for age.")

while True:
    height = input("What's your height in cm? ")
    try:
        height = int(height)
        break
    except ValueError:
        print("Please only enter numerical values for height.")

city = input("What city do you live in? ")

print(f"Hello {name}. You are a {height}cm tall individual of the spritely old age of {age} living in the beautiful city of {city}! lucky you! ")
