# ------------------ Calculations ------------------

def calc_simple_interest(p, r, t):
    return (p * r * t) / 100


def calc_compound_interest(p, r, t, n):
    r = r / 100
    amount = p * (1 + r/n) ** (n * t)
    return amount - p


def calc_emi(p, annual_rate, years):
    monthly_rate = annual_rate / (12 * 100)
    months = years * 12
    emi = (p * monthly_rate * (1 + monthly_rate) ** months) / ((1 + monthly_rate) ** months - 1)
    return emi

def calc_sip(p,r,n):
    r=r/100
    fv = p *(((1+r) ** n - 1)/r)*(1+r)
    return fv

# ------------------ Input Validation ------------------

def get_positive_input(message):
    while True:
        value = float(input(message))
        if value > 0:
            return value
        print("Value must be positive. Try again.")


# ------------------ UI Screens ------------------

def simple_interest_screen():
    print("\n--- Simple Interest Calculator ---")
    p = get_positive_input("Enter principal amount: ")
    r = get_positive_input("Enter rate (% per year): ")
    t = get_positive_input("Enter duration (years): ")
    print("The simple interest is Rs.", calc_simple_interest(p, r, t))


def compound_interest_screen():
    print("\n--- Compound Interest Calculator ---")
    p = get_positive_input("Enter principal amount: ")
    r = get_positive_input("Enter rate (% per year): ")
    t = get_positive_input("Enter duration (years): ")
    n = get_positive_input("Compounding periods per year: ")
    print("The compound interest is Rs.", calc_compound_interest(p, r, t, n))


def emi_screen():
    print("\n--- EMI Calculator ---")
    p = get_positive_input("Enter loan amount: ")
    r = get_positive_input("Enter annual interest rate (%): ")
    t = get_positive_input("Enter loan tenure (years): ")
    print("Your EMI is Rs.", calc_emi(p, r, t))

def sip_screen():
    print("\n--- SIP Calculator ---")
    p = get_positive_input("Enter monthly investment: ")
    r = get_positive_input("Enter monthly interest rate (%): ")
    n = get_positive_input("Enter number of months: ")
    print("Your SIP is Rs.", calc_sip(p,r,n))

# ------------------ Menu ------------------

def main_menu():
    print("\n===== Finance Toolkit =====")
    print("1. Simple Interest")
    print("2. Compound Interest")
    print("3. EMI Calculator")
    print("4. SIP Calculator")
    print("5. Exit")


# ------------------ Entry Point ------------------

while True:
    main_menu()
    choice = input("Choose an option (1/2/3/4/5): ")

    if choice == "1":
        simple_interest_screen()
    elif choice == "2":
        compound_interest_screen()
    elif choice == "3":
        emi_screen()
    elif choice == "4":
        sip_screen()    
    elif choice == "5":
        print("Exiting... Thank you!")
        break
    else:
        print("Invalid input. Try again.")
