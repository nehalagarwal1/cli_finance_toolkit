# Simple interest
def calc_simple_interest(p, r, t):
    return (p * r * t) / 100

# Compound interest
def calc_compound_interest(p, r, t, n):
    r = r / 100  # convert % to decimal
    amount = p * (1 + r/n) ** (n * t)
    return amount - p

# Positive input validator
def get_positive_input(message):
    while True:
        value = float(input(message))
        if value > 0:
            return value
        print("Value must be positive. Try again.")

# Entry point
while True: 
    choice = input("Choose calculator — Simple or Compound? (s/c): ").lower()

    if choice == "s":
        print("\n--- Simple Interest Calculator ---")
        p = get_positive_input("Enter principal amount: ")
        r = get_positive_input("Enter rate (% per year): ")
        t = get_positive_input("Enter duration (years): ")
        print("The simple interest is Rs.", calc_simple_interest(p, r, t))

    elif choice == "c":
        print("\n--- Compound Interest Calculator ---")
        p = get_positive_input("Enter principal amount: ")
        r = get_positive_input("Enter rate (% per year): ")
        t = get_positive_input("Enter duration (years): ")
        n = get_positive_input("Enter number of compounding periods per year: ")
        print("The compound interest is Rs.", calc_compound_interest(p, r, t, n))

    else:
        print("Invalid choice. Please enter 's' or 'c'.")
        continue

    flag = input("Do you want to calculate again? (y/n): ").lower()
    if flag != "y":
        print("Exiting... Thank you!")
        break
