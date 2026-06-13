class InstaUser:
    count_user = 0

    def __init__(self, username, password):
        self.name = username
        self.password = password
        self.follower = []
        self.following = []
        self.friends = []
        InstaUser.count_user += 1

    def show_info(self):
        print(f"name: {self.name}")
        print(f"password: {self.password}")
        print(f"followers:")
        for user in self.follower:
            print(f"{user.name}", end=", ")
        print()
        print(f"following:")
        for user in self.following:
            print(f"{user.name}", end=", ")
        print()
        print(f"friends:")
        for user in self.friends:
            print(f"{user.name}", end=", ")
        print("\n")
        return

    def follow(self, user):
        self.following.append(user)
        user.follower.append(self)
        if user in self.follower:
            self.friends.append(user)
            user.friends.append(self)

    def unfollow(self, user):
        if user in self.following:
            self.following.remove(user)
            user.follower.remove(self)
        if user in self.friends:
            self.friends.remove(user)
            user.friends.remove(self)

    def login(self, password):
        if password in self.password:
            print("logged in successfully")
            # self.show_info()
        else:
            print("Password does not match")

    def edit_name(self, name, new_name):
        if name in self.name:
            self.name = new_name
        else:
            print(f"name {name} could not be found")


while True:
    print("1. create new account \n2. login ")
    choice = input("")
    user_name = input("Enter your username: ")
    user_password = input("Enter your password: ")
    account = InstaUser(user_name, user_password)

    if choice == "1":
        InstaUser(user_name, user_password)
    elif choice == "2":
        account.login(user_password)
        on = True
        while on:
            choice = input("1. edit name \n2. follow user \n3. unfollow user \n4. show information \n5. exit\n ")
            if choice == "1":
                old_name = input("Enter your name: ")
                new_name = input("Enter your new name: ")
                account.edit_name(old_name, new_name)
            elif choice == "2":
                follow_user = input("Enter the user you want to follow: ")
                account.follow(account)
            elif choice == "3":
                unfollow_user = input("Enter the user you want to unfollow: ")
                account.unfollow(unfollow_user)
            elif choice == "4":
                account.show_info()
            elif choice == "5":
                on = False
            else:
                print("Invalid input try again")
    else:
        print("Invalid input try again")
