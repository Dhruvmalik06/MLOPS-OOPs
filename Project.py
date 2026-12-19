class chatbook:
    def __init__(self):
        self.username = ""
        self.password = ""
        self.logged = False
        self.posts = []
        self.messages = []

    def menu(self):
        while True:
            user_input = input("""Welcome to chatbook! How would you like to proceed?
1. Press 1 to signup
2. Press 2 to signin
3. Press 3 to write a post
4. Press 4 to message a friend
5. Press any other key to exit
""")

            if user_input == "1":
                self.signup()
            elif user_input == "2":
                self.signin()
            elif user_input == "3":
                self.write_post()
            elif user_input == "4":
                self.message_friend()
            else:
                print("Goodbye!")
                break

    def signup(self):
        email = input("Enter your email: ").strip()
        password = input("Enter your password: ")
        self.username = email
        self.password = password
        print("You have signed up successfully.\n")

    def signin(self):
        if not self.username or not self.password:
            print("Please sign up first by entering an email and password.\n")
            return

        u_name = input("Enter your email/username: ").strip()
        pass_word = input("Enter your password: ")

        if self.username == u_name and self.password == pass_word:
            print("You have signed in successfully.")
            self.logged = True
        else:
            print("Please enter the correct credentials.")
        print()

    def write_post(self):
        if not self.logged:
            print("Please sign in before writing a post.\n")
            return

        post = input("Write your post: ").strip()
        if post:
            self.posts.append(post)
            print("Post added successfully.\n")
        else:
            print("Post cannot be empty.\n")

    def message_friend(self):
        if not self.logged:
            print("Please sign in before sending a message.\n")
            return

        friend = input("Enter your friend's email/username: ").strip()
        message = input("Enter your message: ").strip()
        if friend and message:
            self.messages.append((friend, message))
            print("Message sent successfully.\n")
        else:
            print("Friend name and message cannot be empty.\n")


if __name__ == "__main__":
    obj = chatbook()
    obj.menu()
