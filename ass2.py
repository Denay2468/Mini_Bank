class MiniBank:

    FILE_NAME = "bankdata.txt"
    main_userinfo: dict = {}

    def load_data(self):
        try:
            fileptr = open(self.FILE_NAME, 'r')

            lines = fileptr.readlines()

            for i in lines:
                line = i.strip()
                if line == "":
                    continue

                parts = line.split(",")

                user_id = int(parts[0])
                username = parts[1]
                password = parts[2]
                amount = int(parts[3])

                self.main_userinfo[user_id] = {
                    "r_username": username,
                    "r_passcode": password,
                    "amount": amount
                }

            fileptr.close()

        except OSError:
            print("Error opening data file")

    def save_data(self):
        try:
            fileptr = open(self.FILE_NAME, 'w')

            for uid in self.main_userinfo:
                user = self.main_userinfo[uid]
                line = f"{uid},{user['r_username']},{user['r_passcode']},{user['amount']}\n"
                fileptr.write(line)

            fileptr.close()

        except OSError:
            print("Error saving data")

    def firstOption(self):
        try:
            Option = int(input(
                "Press 1 to login:\n"
                "Press 2 to register:\n"
                "Press 3 to exit:\n"
            ))
        except ValueError:
            print("Numbers only!")
            return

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
            try:
                menu_input = int(input(
                    "\nPress 1 to Transfer:\n"
                    "Press 2 to Withdraw:\n"
                    "Press 3 to Update data:\n"
                    "Press 4 to Deposit:\n"
                ))
            except ValueError:
                print("Numbers only!")
                continue

            if menu_input == 1:
                try:
                    transfer_id = int(input("Enter receiver ID: "))
                except ValueError:
                    print("Invalid ID")
                    continue

                if transfer_id not in self.main_userinfo:
                    print("User not found!")
                    continue

                if transfer_id == LoginID:
                    print("Cannot transfer to yourself!")
                    continue

                try:
                    amount = int(input("Enter amount: "))
                except ValueError:
                    print("Invalid amount")
                    continue

                if self.main_userinfo[LoginID]["amount"] < amount:
                    print("Not enough balance!")
                    continue

                self.main_userinfo[LoginID]["amount"] -= amount
                self.main_userinfo[transfer_id]["amount"] += amount
                self.save_data()

                print("Transfer Successful!")

            elif menu_input == 2:
                try:
                    withdraw_amount = int(input("Enter withdraw amount: "))
                except ValueError:
                    print("Invalid amount")
                    continue

                if self.main_userinfo[LoginID]["amount"] < withdraw_amount:
                    print("Not enough balance!")
                    continue

                self.main_userinfo[LoginID]["amount"] -= withdraw_amount
                self.save_data()
                print("Withdraw Successful!")

            elif menu_input == 3:
                try:
                    update_choice = int(input(
                        "Press 1 change name\n"
                        "Press 2 change password\n"
                    ))
                except ValueError:
                    print("Numbers only!")
                    continue

                if update_choice == 1:
                    new_name = input("Enter new name: ")
                    self.main_userinfo[LoginID]["r_username"] = new_name
                    self.save_data()
                    print("Name updated!")

                elif update_choice == 2:
                    new_pass = input("Enter new password: ")
                    self.main_userinfo[LoginID]["r_passcode"] = new_pass
                    self.save_data()
                    print("Password updated!")

            elif menu_input == 4:
                try:
                    deposit_amount = int(input("Enter deposit amount: "))
                except ValueError:
                    print("Invalid amount")
                    continue

                self.main_userinfo[LoginID]["amount"] += deposit_amount
                self.save_data()
                print("Deposit Successful!")

            else:
                print("Invalid menu option")

            print("\nThank you for using MiniBank")
            choice = input("Press Y to continue: ")
            if choice.lower() != "y":
                break

    def login(self):
        username = input("Enter username: ")
        password = input("Enter password: ")

        uid = self.Existuser(username, password)

        if uid:
            print("Login Successful")
            self.menu(uid)
        else:
            print("Account not found")

    def Existuser(self, username, password):
        for uid in self.main_userinfo:
            if (self.main_userinfo[uid]["r_username"] == username and
                    self.main_userinfo[uid]["r_passcode"] == password):
                return uid
        return None

    def register(self):
        username = input("Enter username: ")

        try:
            amount = int(input("Enter starting amount: "))
        except ValueError:
            print("Amount must be number!")
            return

        pass1 = input("Enter password: ")
        pass2 = input("Confirm password: ")

        if pass1 == pass2:
            new_id = len(self.main_userinfo) + 1

            self.main_userinfo[new_id] = {
                "r_username": username,
                "r_passcode": pass2,
                "amount": amount
            }

            self.save_data()
            print("Registration successful!")
            print("Your ID:", new_id)
        else:
            print("Password mismatch")

if __name__ == "__main__":
    minibank = MiniBank()
    minibank.load_data()

    while True:
        minibank.firstOption()