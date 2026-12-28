
class Canteen:

    def __init__(self):

        self.menu = {
            1:["Idly", 30],
            2:["Dosa", 40],
            3:["Poori", 35],
            4:["Meals", 80],
            5:["Biryani", 120]}

        self.cart=[]
        self.total=0

    # Display Food Menu
    def display_menu(self):

        print("\n------ CANTEEN MENU ------")

        for key, value in self.menu.items():
            print(key, value[0],"- Rs.",value[1])

    # Order Food
    def order_food(self):

        self.display_menu()

        try:
            choice=int(input("\nEnter food number: "))
            if choice in self.menu:

                quantity=int(input("Enter quantity: "))

                if quantity>0:

                    food=self.menu[choice][0]
                    price=self.menu[choice][1]

                    amount=price*quantity

                    self.cart.append([food, quantity, amount])
                    self.total+=amount

                    print("Order successfully placed!")

                else:
                    print("Invalid quantity")

            else:
                print("Invalid food choice")

        except ValueError:
            print("Please enter numbers only")

    # View Bill
    def view_bill(self):

        print("\n------ YOUR BILL ------")

        if len(self.cart)==0:
            print("No orders placed")

        else:

            for item in self.cart:
                print(item[0], "x",item[1],"=",item[2])

            print("-----------------------")
            print("Total Amount: Rs.",self.total)

    # Payment Method
    def payment(self):

        if self.total==0:
            print("No orders available. Please order food first")

        else:

            self.view_bill()

            print("\n------ PAYMENT METHOD ------")
            print("1. Cash")
            print("2. UPI")
            print("3. Card")

            try:
                choice=int(input("Select payment method: "))

                if choice==1:

                    print("Payment Method: Cash")
                    print("Please pay Rs.",self.total)
                    print("Payment Successful!")

                elif choice==2:

                    print("Payment Method: UPI")
                    upi = input("Enter UPI ID: ")

                    if upi.strip()=="":
                        print("Invalid UPI ID")
                        return

                    print("UPI Payment Successful!")

                elif choice==3:

                    print("Payment Method: Card")
                    card = input("Enter last 4 digits of card: ")

                    if len(card)==4 and card.isdigit():
                        print("Card Payment Successful!")

                    else:
                        print("Invalid Card Details")
                        return

                else:
                    print("Invalid Payment Choice")
                    return

                print("\n------ PAYMENT RECEIPT ------")
                print("Total Paid: Rs.", self.total)
                print("Payment Successful!")
                print("Thank you for your payment!")

                self.cart.clear()
                self.total=0

            except ValueError:
                print("Please enter a valid number")

    # Cancel Order
    def cancel_order(self):

        if len(self.cart)==0:
            print("No orders to cancel")

        else:

            self.view_bill()

            self.cart.clear()
            self.total=0

            print("All orders cancelled!")

    # Main Menu
    def main(self):

        while True:

            print("\n===== SMART CANTEEN =====")
            print("1. Display Food Menu")
            print("2. Order Food")
            print("3. View Bill")
            print("4. Payment Method")
            print("5. Cancel Order")
            print("6. Exit")

            try:
                choice=int(input("Enter your choice: "))

                if choice==1:
                    self.display_menu()

                elif choice==2:
                    self.order_food()

                elif choice==3:
                    self.view_bill()

                elif choice==4:
                    self.payment()

                elif choice==5:
                    self.cancel_order()

                elif choice==6:
                    print("Thank you! Visit Again")
                    break

                else:
                    print("Invalid choice. Try again")

            except ValueError:
                print("Please enter numbers only")


#Creating Object
canteen=Canteen()

#Calling Main Method
canteen.main()
