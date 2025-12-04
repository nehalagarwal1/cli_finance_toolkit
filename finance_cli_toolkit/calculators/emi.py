from utils.input_validation import get_positive_input

def calc_emi(p, annual_rate, years):
    monthly_rate = annual_rate / (12 * 100)
    months = int(years * 12)
    if monthly_rate == 0:
        return p / months
    emi = (p * monthly_rate * (1 + monthly_rate) ** months) / ((1 + monthly_rate) ** months - 1)
    return emi

def emi_screen():
    print("\n--- EMI Calculator ---")
    p = get_positive_input("Enter loan amount: ")
    r = get_positive_input("Enter annual interest rate (%): ")
    t = get_positive_input("Enter loan tenure (years): ")
    emi = calc_emi(p, r, t)
    print(f"Your EMI is Rs. {emi:.2f}")
