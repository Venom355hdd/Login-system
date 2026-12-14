##PYthon code
file = open("deinetxt.txt", "a")
file2 = open("deinetxt.txt", "r")

print("1: Registieren")
print("2: Anmelden")


auswahl = input("Was nimmst du 1 oder 2: ")

if auswahl == "1":
    username1 = input("Username: ")
    password1 = input("Password: ")
    file.write(username1 + ":" + password1 + "\n")
    print("Erfolgreich Regisiert")

elif auswahl == "2":
    username = input("Username: ")
    password = input("Password: ")

    if username + ":" + password in file2.read():
        print("Erfolgreich angemeldet")
    else:
        print("Falsche login daten")
else:
    print("Die auswahl gibts nicht")
