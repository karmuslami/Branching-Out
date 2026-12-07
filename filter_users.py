import json


def filter_users_by_name(users, name):
    """
    Filter users by name and prints out the filtered users.
    :param users: All users
    :param name: Filter attribute
    """
    filtered_users = [user for user in users if user["name"].lower() == name.lower()]

    for user in filtered_users:
        print(user)


def filter_users_by_age(users, age):
    """
    Filter users by age and prints out the filtered users.
    :param users: All users
    :param age: Filter attribute
    """
    filtered_users = [user for user in users if user.get("age") == age]

    for user in filtered_users:
        print(user)


def filter_users_by_email(users, email):
    """
    Filter users by email and prints out the filtered users.
    :param users: All users
    :param email: Filter attribute
    """
    filtered_users = [user for user in users if user.get("email", "").lower() == email.lower()]

    for user in filtered_users:
        print(user)


def main():
    """
    Main function handling the user inputs and calling the filter function.
    """
    with open("users.json", "r") as file:
        users = json.load(file)

    filter_option = input("What would you like to filter by? (name, email, age): ").strip().lower()

    if filter_option == "name":
        name_to_search = input("Enter a name to filter users: ").strip()
        filter_users_by_name(users, name_to_search)
    elif filter_option == "age":
        age_to_search = input("Enter an age to filter users: ").strip()
        filter_users_by_age(users, int(age_to_search))
    elif filter_option == "email":
        email_to_search = input("Enter an email to filter users: ").strip()
        filter_users_by_email(users, email_to_search)
    else:
        print("Filtering by that option is not yet supported.")


if __name__ == "__main__":
    main()
