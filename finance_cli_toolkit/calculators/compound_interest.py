from utils.input_validation import get_positive_input

def calc_compound_interest(p, r, t, n):
    r = r / 100  # convert percentage to decimal
    amount = p * (1 + r / n) ** (n * t)
    return amount - p

def compound_interest_screen():
    print("\n--- Compound Interest Calculator ---")
    p = get_positive_input("Enter principal amount: ")
    r = get_positive_input("Enter rate (% per year): ")
    t = get_positive_input("Enter duration (years): ")
    n = get_positive_input("Compounding periods per year: ")
    ci = calc_compound_interest(p, r, t, n)
    print(f"Compound Interest: Rs. {ci:.2f}")

