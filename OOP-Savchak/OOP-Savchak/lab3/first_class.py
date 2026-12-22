class MyName:
    total_names = 0

    def __init__(self, name=None):
        self.name = self.anonymous_user().name if name is None else name
        MyName.total_names += 1
        self.my_id = MyName.total_names

    @property
    def whoami(self):
        return f"Мене звати {self.name}"

    def create_email(self, domain="itcollege.lviv.ua"):
        return f"{self.name.lower()}@{domain}"

    @property
    def my_email(self):
        return self.create_email()

    @classmethod
    def anonymous_user(cls):
        return cls("Anonymous")

    @staticmethod
    def say_hello(message="Привіт!"):
        return message


if __name__ == "__main__":
    for name in ("Oleh", None):
        person = MyName(name)
        print(person.my_id, person.whoami, person.my_email)
    print(MyName.say_hello(), MyName.total_names)
