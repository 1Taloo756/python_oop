# name = "Danny"

# print(name.upper())
from datetime import datetime


class Dog:
    def __init__(self, name, bread, owner):
        self.name = name
        self.bread = bread
        self.owner = owner

    def bark(self):
        print("Whooof wooof")


class Owner:
    def __init__(self, name, address, contact_number):
        self.name = name
        self.address = address
        self.contact_number = contact_number


owner1 = Owner("Ali", "Aferica", "111")
owner2 = Owner("Ahmed", "New york", "0000")
dog1 = Dog("tom", "xyz", owner1)
print(dog1.owner.name)

dog2 = Dog("alom", "abc", owner2)
print(dog2.owner.name)
# name mangled
# __name is not access outside class


class User:
    def __init__(self, username, email, password):
        self.username = username
        # self._email = email
        self._email = email
        self.password = password

    @property
    def email(self):
        print("Email accessed")
        return self._email

    @email.setter
    def email(self, new_email):
        if "@" in new_email:
            self._email = new_email

    # def clean_email(self):
    #     return self._email.lower().strip()

    # def get_email(self):
    #     print(f"Email accessed at {datetime.now()}")
    #     return self._email

    # def set_email(self, new_email):
    #     if "@" in new_email:
    #         self._email = new_email


user1 = User("Talha", "tal@gmail.com", "12345")
user1.email = "this is not an email"
print(user1.email)
# print(user1.get_email())
# user1.set_email("fiuddisfifksdnfknsi")
# print(user1.get_email())

# print(user1.clean_email())
