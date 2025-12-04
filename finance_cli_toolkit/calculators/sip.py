from utils.input_validation import get_positive_input

def calc_sip(p, annual_rate, months):
    # Convert annual rate to monthly decimal rate
    r = (annual_rate / 12) / 100
    fv = p * (((1 + r) ** months - 1) / r) * (1 + r)
    return fv

def sip_screen():
    print("\n--- SIP Calculator ---")
    p = get_positive_input("Enter monthly investment: ")
    annual_rate = get_positive_input("Enter annual interest rate (% per year): ")
    n = get_positive_input("Enter number of months: ")
    fv = calc_sip(p, annual_rate, n)
    print(f"Future value of SIP: Rs. {fv:.2f}")
