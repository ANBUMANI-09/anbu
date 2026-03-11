acc_no = int(input("Enter account number: "))
name = input("Enter account holder name: ")
deposit = int(input("Enter deposit amount: "))

if deposit > 500:
    print("\nAccount created successfully")
    print("Account Number:", acc_no)
    print("Name:", name)
    print("Balance:", deposit)
else:
    print("\nMinimum deposit should be 500 or above")
    print("Account not created")
    
acc_no = int(input("Enter account number: "))
name = input("Enter account holder name: ")
deposit = int(input("Enter deposit amount: "))

if deposit > 500:
    print("\nAccount created successfully")
    print("Account Number:", acc_no)
    print("Name:", name)
    print("Balance:", deposit)
else:
    print("\nMinimum deposit should be 500 or above")
    print("Account not created")

while True:
    print("1.deposit")
    print("2.withdraw")
    print("3.balance")
    print("4.exit")
    choice=int(input("enter your choice:"))
    if choice == 1:
        amount=int(input("enter deposit amount:"))
        deposit=deposit+amount
        print("deposit successfully")
    elif choice == 2:
        amount=int(input("enter withdraw amount:"))
        if amount<=deposit:
            deposit=deposit-amount
            print("withdraw successfully")
        else:
            print("insufficient balance")
    elif choice ==3:
        print("you balance is:",deposit)
    elif choice ==4:
        print("thank you! visit again,")
        break
    else:

        print("transcation error")
