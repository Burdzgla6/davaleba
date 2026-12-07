# Logbook

while True:
    note = input("Enter a note (type 'exit' to quit): ")
    if note.strip().lower() == "exit":
        break

    with open("journal.txt", "a", encoding="utf-8") as file:
        file.write(note + "\n")

print('The program has ended!')


# Filter products by price

import csv


with open("products.csv", "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)
    products = list(reader)
    fieldnames = reader.fieldnames


while True:
    try:
        min_price = float(input('Enter the minimum price: '))
        break
    except ValueError:
        print('Please enter a number!')


filtered_products = []

for product in products:
    if float(product["price"]) > min_price:
        filtered_products.append(product)


with open("filtered_products.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(filtered_products)

print('Filtered products have been saved!')


# Contacts Book

import csv

FILE_NAME = "contacts.csv"


def read_contacts():
    with open(FILE_NAME, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        return list(reader)



def show_contacts():
    contacts = read_contacts()

    if not contacts:
        print('There are no contacts.')
        return

    for contact in contacts:
        print(
            f"name: {contact['name']} | "
            f"phone: {contact['phone']} | "
            f"email: {contact['email']}"
        )



def add_contact():
    name = input('Enter name: ')
    phone = input('Enter phone number: ')
    email = input('Enter email: ')

    with open(FILE_NAME, "a", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["name", "phone", "email"]
        )

        writer.writerow({
            "name": name,
            "phone": phone,
            "email": email
        })

    print('Contact added!')



def search_contact():
    name = input('Enter the name to search for: ').strip()
    contacts = read_contacts()

    found = False

    for contact in contacts:
        if contact["name"].lower() == name.lower():
            print(
                f"name: {contact['name']} | "
                f"phone: {contact['phone']} | "
                f"email: {contact['email']}"
            )
            found = True

    if not found:
        print('No such contact could be found.')



def delete_contact():
    name = input('Enter the name to delete: ').strip()
    contacts = read_contacts()

    updated_contacts = []
    deleted = False

    for contact in contacts:
        if contact["name"].lower() == name.lower() and not deleted:
            deleted = True
        else:
            updated_contacts.append(contact)

    if deleted:
        with open(FILE_NAME, "w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(
                file,
                fieldnames=["name", "phone", "email"]
            )

            writer.writeheader()
            writer.writerows(updated_contacts)

        print('Contact deleted!')
    else:
        print('No such contact could be found.')



while True:
    print('\n1.View all contacts')
    print('2.Add contact')
    print('3.Search a contact by name')
    print('4. Delete a contact')
    print('5.Exit')

    choice = input('Select an action: ')

    if choice == "1":
        show_contacts()

    elif choice == "2":
        add_contact()

    elif choice == "3":
        search_contact()

    elif choice == "4":
        delete_contact()

    elif choice == "5":
        print('The program has ended!')
        break

    else:
        print('Wrong choice! Try again.')
