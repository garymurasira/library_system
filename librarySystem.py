import datetime
import json

class Base:
    def __init__(self):
        self.created_at = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


class Book(Base):
    def __init__(self, title, author, year, isborrowed=False):
        super().__init__()
        self.title = title
        self.author = author
        self.year = year
        self.isborrowed = isborrowed
        self.history = []

    def to_json(self):
        return json.dumps({
            "title": self.title,
            "author": self.author,
            "year": self.year,
            "isborrowed": self.isborrowed,
            "created_at": self.created_at,
            "history": self.history
        }, indent=4)


class User(Base):
    def __init__(self, name, email, password):
        super().__init__()
        self.name = name
        self.email = email
        self.password = password

    def to_json(self):
        return json.dumps({
            "name": self.name,
            "email": self.email,
            "password": self.password,
            "created_at": self.created_at
        }, indent=4)


def checkout(book, user):
    if book.isborrowed:
        print(json.dumps({"status": "failed", "message": f"{book.title} is already borrowed"}, indent=4))
    else:
        book.isborrowed = True
        activity = {
            "action": "borrowed",
            "by": user.name,
            "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        book.history.append(activity)
        print(json.dumps({"status": "success", "message": f"{book.title} checked out by {user.name}", "activity": activity}, indent=4))


def return_book(book, user):
    if not book.isborrowed:
        print(json.dumps({"status": "failed", "message": f"{book.title} was not borrowed"}, indent=4))
    else:
        book.isborrowed = False
        activity = {
            "action": "returned",
            "by": user.name,
            "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        book.history.append(activity)
        print(json.dumps({"status": "success", "message": f"{book.title} returned by {user.name}", "activity": activity}, indent=4))


user1 = User("John", "john@email.com", "1234")
print(user1.to_json())

book1 = Book("The Great Gatsby", "Fitzgerald", 1925)
print(book1.to_json())

checkout(book1, user1)
return_book(book1, user1)
checkout(book1, user1)
checkout(book1, user1)

print(book1.to_json())
