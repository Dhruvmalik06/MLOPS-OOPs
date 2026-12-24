# So could you tell me what is the difference between method and the function?

# so the main difference is that the function is being written in the standalone format or declared separately while;
# the Method is the function that is  being written inside the class which belongs to an object

# function is called directly through its name like func(data)
# whereas the Method is called by using the dot.method()

# function only operates on the given data explicitly
# whereas the method can read and modify the data the objects internal state or attribute


# # list = [1,2,3,4,5,6,7,8,9]

# # a = len(list)
# # print(a)

# from Project import chatbook

# user = chatbook
# user.message_friend()
# print(user._chatbook__name)
# so that used self.__name is used by the proper hidding oif the main or important info , which is being writtenin the format of like this user._classname__attribute

# so you know that the id of object of any class is similar to the id of self because that actually imagines as the argument passed in the obj either as self or any kind of argument no matter what those both are same 

# in this hidding the important and usefull information the getter and setter is being used to set and get the important information in the classs 



# from Project import chatbook

# user = chatbook()
# print(user.get_name())
# user.set_name("Dhruv")
# print(user.get_name())


# from Project import chatbook

# user1 = chatbook()
# print(user1.id)


# user2 = chatbook()
# print(user2.id)

# user3 = chatbook()
# print(user3.id)



# from Project import chatbook

# user1 = chatbook()
# print(user1.id)

# chatbook.set_id(10)
# user2 = chatbook()
# print(user2.id)


# user3 = chatbook()
# print(user3.id)


# learning the inheritence through the lecture using the class

# class Animal:
#     def __init__(self, name):
#         self.name = name
        
#     def speak(self):
#         print(f"{self.name} speaks so loud out")  
        
        
# class Dog(Animal):
#     def speak(self):
#         print(f"{self.name} barks")    
        
# a = Animal("Lion")
# a.speak()         

# b = Dog("JOJO")
# b.speak()