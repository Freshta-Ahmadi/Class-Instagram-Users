from bank_class import BankSystem

owner = input("enter your name: ")
account = BankSystem(owner)
open_ = True
while open_:
    choice = input("1. To add money in your account \n2. To catch money from your account \n3. To see savings "
                   "\n4. exit\n")
    if choice == "1":
        amount = int(input("how match you want to add: "))
        account.deposit(amount)
        print(f"{owner} deposited {amount} $.{owner}'s whole money is {account.balance}")
    elif choice == "2":
        amount = int(input("how match you want to withdraw: "))
        if account.balance == 0.0:
            print(f"you don't have enough money")
        else:
            account.withdraw(amount)
            print(f"{owner} withdrew {amount} $.{owner}'s remain is {account.balance} ")
    elif choice == "3":
        account.show_remain()
        print(f"your saving is {account.balance}")
    elif choice == "4":
        open_ = False
