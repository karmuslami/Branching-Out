import json


def filter_users_by_name(users, name):
    """
    Returns the users filtered by name.
    :param users: All users
    :param name: Filter attribute
    :return: List of filtered users as dictionaries
    """
    return [user for user in users if user["name"].lower() == name.lower()]


def filter_users_by_age(users, age):
    """
    Returns the users filtered by age.
    :param users: All users
    :param age: Filter attribute
    :return: List of filtered users as dictionaries
    """
    if age.isdigit():
        return [user for user in users if user.get("age") == int(age)]
    else:
        return []


def filter_users_by_email(users, email):
    """
    Returns the users filtered by email.
    :param users: All users
    :param email: Filter attribute
    :return: List of filtered users as dictionaries
    """
    return [user for user in users if user.get("email", "").lower() == email.lower()]


def print_results(filter_results):
    """
    Prints the content of filter_results.
    :param filter_results: List of filtered users
    """
    if filter_results:
        print("\nSearch results:\n")
        for user in filter_results:
            print(f"ID: {user['id']}")
            print(f"Name: {user['name']}")
            print(f"Age: {user['age']}")
            print(f"Email: {user['email']}\n")
    else:
        print("No users found.")


def main():
    """
    Main function handling the user inputs and calling the filter function.
    """
    try:
        with open("users.json", "r", encoding="utf-8") as file:
            users = json.load(file)

    except FileNotFoundError:
        print("File users.json not found!")
        return

    except json.JSONDecodeError:
        print("Invalid JSON file users.json!")
        return

    filter_option = input("What would you like to filter by? (name, email, age): ").strip().lower()
    filter_results = []  #list of user dictionaries

    if filter_option == "name":
        name_to_search = input("Enter a name to filter users: ").strip()
        filter_results = filter_users_by_name(users, name_to_search)
    elif filter_option == "age":
        age_to_search = input("Enter an age to filter users: ").strip()
        filter_results = filter_users_by_age(users, age_to_search)
    elif filter_option == "email":
        email_to_search = input("Enter an email to filter users: ").strip()
        filter_results = filter_users_by_email(users, email_to_search)
    else:
        print("Filtering by that option is not yet supported.")
        return

    print_results(filter_results)


if __name__ == "__main__":
    main()
