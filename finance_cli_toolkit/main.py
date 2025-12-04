from calculators.simple_interest import simple_interest_screen
from calculators.compound_interest import compound_interest_screen
from calculators.emi import emi_screen
from calculators.sip import sip_screen

def main_menu():
    print("\n===== Finance Toolkit =====")
    print("1. Simple Interest")
    print("2. Compound Interest")
    print("3. EMI Calculator")
    print("4. SIP Calculator")
    print("5. Exit")

if __name__ == '__main__':
    while True:
        main_menu()
        choice = input("Choose an option (1/2/3/4/5): ").strip()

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
