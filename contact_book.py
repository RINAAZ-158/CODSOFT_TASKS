contacts = {}

while True:
    ch = input("\n1.Add 2.View 3.Search 4.Update 5.Delete 6.Exit: ")

    if ch in ["1", "4"]:
        name = input("Name: ")
        contacts[name] = [input("Phone: "), input("Email: "), input("Address: ")]
    elif ch == "2":
        for name, info in contacts.items():
            print(name, info)
    elif ch == "3":
        q = input("Search: ")
        print([ (k, v) for k, v in contacts.items() if q in k or q in v[0] ])
    elif ch == "5":
        contacts.pop(input("Delete Name: "), None)
    elif ch == "6":
        break
