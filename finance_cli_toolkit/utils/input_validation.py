def get_positive_input(msg):
    while True:
        try:
            value = float(input(msg))
            if value > 0:
                return value
            print("Value must be positive! Try again.")
        except ValueError:
            print("Invalid input, please enter a number.")
