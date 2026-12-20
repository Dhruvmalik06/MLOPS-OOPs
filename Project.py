class chatbook:
    # this is the static method we are doing as the normal attrivute cant access them directly due the hidding reasons so we are creating the static method for it
    __user_id = 0 #this can only be accessed through class, cant be accessed directly as the variable 
    
    def __init__(self):
        
        self.id = chatbook.__user_id #so as the variable we have accedded the id through this syuntax
        chatbook.__user_id += 1 # this we have incremented due to the reason of print
        self.username = ""
        self.password = ""
        self.logged = False
        self.posts = []
        self.messages = []





# creating the getter method for the static method
    @staticmethod
    def get_id():
        return chatbook.__user_id
    
    
    @staticmethod
    def set_id(val):
        chatbook.__user_id = val




    def get_name(self):
        return self.__name
    
    
    def set_name(self, value):
        self.__name = value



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
