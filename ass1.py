class MiniBank:

    main_userinfo: dict = {}

    def firstOption(self):
        Option: int = int(input(
            "Press 1 to login:\n"
            "Press 2 to register:\n"
            "Press 3 to exit:\n"
        ))

        if Option == 1:
            self.login()
        elif Option == 2:
            self.register()
        elif Option == 3:
            print("Thanks for using MiniBank")
            exit()
        else:
            print("Invalid option")

    def menu(self, LoginID):
        while True:
            menu_input: int = int(input(
                "\nPress 1 to Transfer:\n"
                "Press 2 to Withdraw:\n"
                "Press 3 to Update data:\n"
            ))

            if menu_input == 1:
                transfer_id: int = int(input(
                    "Please enter receiver ID to transfer: "
                ))

                if transfer_id not in self.main_userinfo:
                    print("User not found!")
                    continue

                if transfer_id == LoginID:
                    print("Cannot transfer to your own account!")
                    continue

                print("Transfer to ID:", transfer_id)
                print("Transfer from ID:", LoginID)

                amount: int = int(input(
                    f"Enter amount to transfer to ID {transfer_id}: "
                ))

                if self.main_userinfo[LoginID]["amount"] < amount:
                    print("Not enough balance!")
                    deposit: int = int(input(
                        "Enter amount to deposit first: "
                    ))
                    self.main_userinfo[LoginID]["amount"] += deposit

                self.main_userinfo[LoginID]["amount"] -= amount
                self.main_userinfo[transfer_id]["amount"] += amount

                print("Transfer Successful!")
                print("Your Balance is:",
                      self.main_userinfo[LoginID]["amount"])

            elif menu_input == 2:
                withdraw_amount: int = int(input(
                    "Enter amount to withdraw: "
                ))

                if self.main_userinfo[LoginID]["amount"] < withdraw_amount:
                    print("Not Enough Balance")
                    deposit: int = int(input(
                        "Enter amount to deposit first: "
                    ))
                    self.main_userinfo[LoginID]["amount"] += deposit

                self.main_userinfo[LoginID]["amount"] -= withdraw_amount

                print("Withdraw Successful!")
                print("Remaining balance:",
                      self.main_userinfo[LoginID]["amount"])

            elif menu_input == 3:
                update_choice: int = int(input(
                    "Press 1 to change name\n"
                    "Press 2 to change Password\n"
                    "Press 3 to deposit money\n"
                ))

                if update_choice == 1:
                    new_name: str = input("Enter new name: ")
                    self.main_userinfo[LoginID]["r_username"] = new_name
                    print("Name updated successfully!")

                elif update_choice == 2:
                    new_pass: str = input("Enter New Password: ")
                    self.main_userinfo[LoginID]["r_passcode"] = new_pass
                    print("Password updated successfully!")

                elif update_choice == 3:
                    deposit_amount: int = int(input(
                        "Enter deposit amount: "
                    ))
                    self.main_userinfo[LoginID]["amount"] += deposit_amount
                    print("Deposit Successful!")
                    print("New balance:",
                          self.main_userinfo[LoginID]["amount"])
                    
            print("\nThank you for using MiniBank")
            choice = input(
                "Press Y to keep going or any other key to Exit: "
            )
            if choice.lower() != "y":
                break

    def login(self):
        print("_____Login Page_____")
        l_username: str = input("Please enter your name to Login: ")
        l_passcode: str = input("Fill your password: ")

        existuser = self.Existuser(l_username, l_passcode)

        if existuser:
            print("__Login Successful__")
            LoginId: int = existuser
            self.menu(LoginId)
        else:
            print("Account doesn't exist")

    def Existuser(self, l_username, l_passcode):
        user_count = len(self.main_userinfo)
        for i in range(1, user_count + 1):
            if (
                self.main_userinfo[i]["r_username"] == l_username
                and self.main_userinfo[i]["r_passcode"] == l_passcode
            ):
                return i
        return None

    def register(self):
        print("____Register Page____")
        r_username: str = input("Please enter your name to Register: ")
        r_amount: int = int(input("Settle amount: "))
        r_passcode1: str = input("Set your password: ")
        r_passcode2: str = input("Confirm your password: ")

        if r_passcode1 == r_passcode2:
            print("Account Registration Successful")

            id: int = self.checkingUserCount()

            userinfoform: dict = {
                id: {
                    "r_username": r_username,
                    "r_passcode": r_passcode2,
                    "amount": r_amount,
                }
            }

            self.main_userinfo.update(userinfoform)

            print("___Registration Successful___")
            print("Your ID is:", id)
            print(self.main_userinfo)
        else:
            print("Try Again")

    def checkingUserCount(self):
        count = len(self.main_userinfo)
        return count + 1


if __name__ == "__main__":
    minibank: MiniBank = MiniBank()
    while True:
        minibank.firstOption()