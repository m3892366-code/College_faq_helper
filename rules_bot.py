
print("WELCOME TO COLLEGE HELPER BOT!")

while True:
    print("\nWhat do you want to know?")
    print("1. Library Rules")
    print("2. Exam Rules")
    print("3. Bus Pass Rules")
    print("4. Exit")

    choice = input("Enter your choice: ").lower()

    if choice == "library" or choice == "1":
        print("Library Rules:")
        print("Maintain silence and return books on time.")

    elif choice == "exam" or choice == "2":
        print("Exam Rules:")
        print("Bring your ID card and hall ticket.")

    elif choice == "bus pass" or choice == "3":
        print("Bus Pass Rules:")
        print("Carry your valid bus pass while travelling.")

    elif choice == "exit" or choice == "4":
        print("Thank you! Have a nice day!")
        break

    else:
        print("Sorry! Invalid choice. Please try again.")
