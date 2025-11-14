valid = False

while not valid:   # using nested while loop
    try:
        n = int(input("Enter a number: "))
        # enter an even number
        if n % 2 == 0:
            print("bye")
            valid = True
        else:
            print("Invalid")
    except ValueError:
        print("Invalid")
