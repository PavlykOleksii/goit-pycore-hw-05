def input_error(func):      # декоратор ловить типові помилки введення і повертає повідомлення користувачу    
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError:
            return "Give me name and phone please."
        except IndexError:
            return "Enter the argument for the command"
        except KeyError:
            return "Contact not found."
    return inner


def parse_input(user_input):    
    cmd, *args = user_input.split() # перше слово - команда, решта - аргументи
    cmd = cmd.strip().lower()
    return cmd, *args


@input_error
def add_contact(args, contacts):        # якщо контакт вже існує - буде перезаписаний    
    name, phone = args
    contacts[name] = phone
    return "Contact added."


@input_error
def change_contact(args, contacts):
    name, phone = args

    if name not in contacts:        # змінювати можна тільки той контакт, який вже є в словнику
        return "Contact not found."

    contacts[name] = phone
    return "Contact updated."


@input_error
def show_phone(args, contacts):
    name = args[0]      # якщо контакту немає - спрацює KeyError, його зловить декоратор
    
    return contacts[name]


def show_all(contacts):
    if not contacts:
        return "No contacts saved."

    result = ""
    for name, phone in contacts.items():
        result += f"{name}: {phone}\n"

    return result.strip()


def main():
    contacts = {}
    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ")

        
        if not user_input.strip():      # порожній рядок - просто просимо команду знову
            print("Invalid command.")
            continue

        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break

        elif command == "hello":
            print("How can I help you?")

        elif command == "add":
            print(add_contact(args, contacts))

        elif command == "change":
            print(change_contact(args, contacts))

        elif command == "phone":
            print(show_phone(args, contacts))

        elif command == "all":
            print(show_all(contacts))

        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()
