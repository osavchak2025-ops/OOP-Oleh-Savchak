from pathlib import Path


class MyName:
    total_names = 0
    greeting = "Привіт!"

    def __init__(self, name=None, domain="itcollege.lviv.ua"):
        if name is None:
            name = "Anonymous"
        if not isinstance(name, str) or not name.isalpha():
            raise ValueError("В імені мають бути тільки літери")
        self.__name = name[0].upper() + name[1:]
        self.domain = domain
        MyName.total_names += 1
        self.my_id = MyName.total_names

    @property
    def name(self):
        return self.__name

    @property
    def whoami(self):
        return f"Мене звати {self.name}"

    @property
    def name_length(self):
        return len(self.name)

    def create_email(self, domain=None):
        return f"{self.name.lower()}@{domain or self.domain}"

    @property
    def my_email(self):
        return self.create_email()

    @property
    def full_name(self):
        return f"№{self.my_id} — {self.name} ({self.my_email})"

    @classmethod
    def anonymous_user(cls):
        return cls("Anonymous")

    @classmethod
    def set_greeting(cls, message):
        cls.greeting = message

    @staticmethod
    def say_hello(message=None):
        return MyName.greeting if message is None else message

    def save_to_file(self, path="users.txt"):
        with open(path, "a", encoding="utf-8") as file:
            print(self.full_name, file=file)


if __name__ == "__main__":
    names = ("ira", None, "maksym", "oleh")
    users = [MyName(name) for name in names]
    path = Path(__file__).with_name("users.txt")
    # Кожен запуск формує новий список без повторів.
    path.write_text("", encoding="utf-8")
    for user in users:
        print(user.full_name, "Літер:", user.name_length)
        user.save_to_file(path)
    print("Імен:", len(names), "Об’єктів:", MyName.total_names)
    print(users[-1].whoami, users[-1].create_email("example.org"))
    print(MyName.say_hello("Привіт, Олеже!"))
    MyName.set_greeting("Вітаю групу КН-230!")
    print(MyName.say_hello())
    for bad in ("Oleh2", "O leh", "!", ""):
        try:
            MyName(bad)
        except ValueError as error:
            print(repr(bad), error)
