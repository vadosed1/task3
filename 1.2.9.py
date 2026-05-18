#варіант 9
class Book:
    def __init__(self, title, author):
        self.__title = title
        self.__author = author

    def get_title(self):
        return self.__title

    def get_author(self):
        return self.__author

    def set_author(self, new_author):
        self.__author = new_author

title = input("Введіть назву книги: ")
author = input("Введіть автора: ")

book = Book(title, author)

print("\nІнформація про книгу:")
print("Назва:", book.get_title())
print("Автор:", book.get_author())

new_author = input("\nВведіть нового автора: ")
book.set_author(new_author)

print("\nОновлені відомості:")
print("Назва:", book.get_title())
print("Автор:", book.get_author())