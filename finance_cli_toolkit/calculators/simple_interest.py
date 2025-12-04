from utils.input_validation import get_positive_input

def calc_simple_interest(p, r, t):
    return (p * r * t) / 100

def simple_interest_screen():
    print("\n--- Simple Interest Calculator ---")
    p = get_positive_input("Enter principal amount: ")
    r = get_positive_input("Enter rate (% per year): ")
    t = get_positive_input("Enter duration (years): ")
    si = calc_simple_interest(p, r, t)
    print(f"Simple Interest: Rs. {si:.2f}")
