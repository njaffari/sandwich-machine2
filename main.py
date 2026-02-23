import data
from sandwich_maker import SandwichMaker
from cashier import Cashier

resources = data.resources
recipes = data.recipes


sandwich_maker_instance = SandwichMaker(resources)
cashier_instance = Cashier()

def main():
    is_on = True
    while is_on:
        choice = input("What sandwich size would you like? (small/medium/large/off/report): ").lower()
        
        if choice == "off":
            is_on = False
        elif choice == "report":
            for item, amount in sandwich_maker_instance.machine_resources.items():
                print(f"{item.capitalize()}: {amount}")
        elif choice in recipes:
            sandwich = recipes[choice]
            
            if sandwich_maker_instance.check_resources(sandwich["ingredients"]):
                coins = cashier_instance.process_coins()
                
                if cashier_instance.transaction_result(coins, sandwich["cost"]):
                    sandwich_maker_instance.make_sandwich(choice, sandwich["ingredients"])
        else:
            print("Invalid selection. Please try again.")

if __name__ == "__main__":
    main()