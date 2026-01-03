# Initialization of stock and items
beverages = {
    'bev1': {'name': 'Pepsi', 'category': 'Chilled Drink', 'code': 'A1', 'cost': 2.50, 'quantity': 10},
    'bev2': {'name': 'Bru coffee', 'category': 'Hot Drink', 'code': 'A2', 'cost': 5.00, 'quantity': 10},
    'bev3': {'name': 'Akosoy Iced Tea', 'category': 'Chilled Drink', 'code': 'A3', 'cost': 2.50, 'quantity': 10},
    'bev4': {'name': 'powerzz', 'category': 'Chilled Drink', 'code': 'A4', 'cost': 10.00, 'quantity': 10},
    'bev5': {'name': 'Mountain dew', 'category': 'Chilled Drink', 'code': 'B1', 'cost': 3.75, 'quantity': 10},
    'bev6': {'name': 'PRIME', 'category': 'Chilled Drink', 'code': 'B2', 'cost': 15.50, 'quantity': 10},
    'bev7': {'name': 'Pocari Sweat', 'category': 'Chilled Drink', 'code': 'B3', 'cost': 5.00, 'quantity': 10},
    'bev8': {'name': 'Black Tea', 'category': 'Hot Drink', 'code': 'B4', 'cost': 7.50, 'quantity': 10},
}
treats = {
    'treat1': {'name': 'Ham Sandwich', 'category': 'Substantial Treat', 'code': 'C1', 'cost': 7.50, 'quantity': 10},
    'treat2': {'name': 'Bun', 'category': 'Simple Treat', 'code': 'C2', 'cost': 3.75, 'quantity': 10},
    'treat3': {'name': 'Cheetos Chips', 'category': 'Substantial Treat', 'code': 'C3', 'cost': 9.50, 'quantity': 10},
    'treat4': {'name': 'Dates Nut Bar', 'category': 'Simple Treat', 'code': 'C4', 'cost': 3.75, 'quantity': 10},
    'treat5': {'name': 'Burger', 'category': 'Substantial Treat', 'code': 'D1', 'cost': 8.25, 'quantity': 10},
    'treat6': {'name': 'Bounty', 'category': 'Simple Treat', 'code': 'D2', 'cost': 2.25, 'quantity': 10},
    'treat7': {'name': 'Cheetos', 'category': 'Substantial Treat', 'code': 'D3', 'cost': 9.00, 'quantity': 10},
    'treat8': {'name': 'OUT OF STOCK', 'category': 'N/A', 'code': 'D4', 'cost': 0.00, 'quantity': 0},
}
# These dictionaries hold details for beverages and treats, including names, types, codes, prices, and available amounts.

stock = {'beverages': beverages, 'treats': treats}

# This combines beverages and treats into a single stock dictionary.

# Function definitions
def show_stock():  # Displays the current stock.
    print("\nAvailable Items:")
    for section, products in stock.items():
        print(f"\n{section.title()}:")
        for product in products.values():
            print(f" - {product['code']} | {product['name']} | ${product['cost']:.2f} | Available: {product['quantity']}")

def locate_item(code):  # Searches for an item by code, ignoring case.
    for products in stock.values():
        for product in products.values():
            if product['code'].lower() == code.lower():
                return product
    return None

def compute_sum(basket):  # Calculates the total price of items in the basket.
    return sum(product['cost'] for product in basket)

def handle_payment(amount_due):  # Manages user payment and calculates change.
    while True:
        try:
            paid = float(input(f"\nTotal due: ${amount_due:.2f}. Enter payment amount: "))
            if paid >= amount_due:
                return paid - amount_due  # Returns change if any.
            else:
                print(f"Not enough. You need ${amount_due - paid:.2f} more.")
        except ValueError:
            print("Invalid amount. Try again with numbers.")

def recommend_item(last_category):  # Suggests items based on the last added item's category.
    recommendations = {
        'Chilled Drink': 'Substantial Treat',
        'Hot Drink': 'Simple Treat',
        'Substantial Treat': 'Chilled Drink',
        'Simple Treat': 'Hot Drink'
    }  # Maps categories to complementary ones.
    return recommendations.get(last_category, None)

def show_recommendations(category):  # Shows items matching the recommended category that are in stock.
    print(f"\nRecommended {category.title()}:")
    for section, products in stock.items():
        for product in products.values():
            if product['category'] == category and product['quantity'] > 0:
                print(f" - {product['code']} | {product['name']} | ${product['cost']:.2f} | Available: {product['quantity']}")

# Main program logic
def operate_machine():
    while True:
        print("\nGreetings! I'm your Vending Assistant!")
        basket = []  # User's selection basket.
        recommendation_given = False

        if input("Want to view the stock? (Y/N): ").strip().lower() == 'y':
            show_stock()  # Shows stock if requested.

        # Item selection loop
        while True:
            code_input = input("\nInput the code for your item [or 'finish' to stop]): ").strip()
            if code_input.lower() == 'finish':
                break  # Ends selection.
            item = locate_item(code_input)

            if item:
                if item['quantity'] > 0:  # Checks availability.
                    print(f"{item['name']} is ${item['cost']:.2f}.")
                    basket.append(item)
                    item['quantity'] -= 1
                    print(f"Added {item['name']} to your basket.")

                    if not recommendation_given:
                        rec_category = recommend_item(item['category'])  # Suggests complementary items.
                        if rec_category:
                            if input(f"See {rec_category} suggestions? (Y/N): ").strip().lower() == 'y':
                                show_recommendations(rec_category)
                        recommendation_given = True
                else:
                    print(f"Oops, {item['name']} is unavailable.")
            else:
                print("Code not recognized. Try again.")

        # Checkout
        if basket:  # Processes purchase if basket has items.
            print("\nYour selections:")
            for item in basket:
                print(f" - {item['name']} | ${item['cost']:.2f}")
            total = compute_sum(basket)  # Gets total.
            refund = handle_payment(total)  # Handles payment.

            print("\nPurchase complete!")
            if refund > 0:
                print(f"Refund: ${refund:.2f}")
            print("Thanks for buying!")
        else:
            print("Basket is empty.")

        # Continue or exit
        if input("\nAnother transaction? (Y/N): ").strip().lower() != 'y':
            print("Thanks for visiting! Goodbye!")
            break  # Exits if not continuing.

if __name__ == "__main__":
    operate_machine()
    
# Starts the vending machine operation.