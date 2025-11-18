#Lets Buil!!
contacts = []

def Home():
    name = input("Enter Name :")
    phone = input("Enter Phone :")
    contacts.append(name)
    contacts.append(phone)

def save_contact():
    with open("contacts.txt","w") as file:
        name, phone = contacts
        file.write(name+"," + phone)
        

print("Contact Systems")
print("\n 01. Add \n 02. Read \n 03. Exit")
opt = input("Choose an option: ")

if opt == '1':
    Home()
elif opt == '2':
    with open("contacts.txt","r") as file:
        data = file.read()
        print("Contacts: ",data)
elif opt == '3':
    save_contact()
    print("Exiting...")
    exit()