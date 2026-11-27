#10) მომხმარებელს 3 მცდელობა აქვს სწორი PIN კოდის შეყვანისთვის. თუ შეიყვანს სწორად, დაიბეჭდება "Access Granted", სხვა შემთხვევაში "Access Denied" გამოიყენეთ პირობითი განცხადებები
pin = "1234"
attemps = 0

while attemps < 3:
    password = input("enter pin:")

    if password == pin:
        print("access granted")
        break
    else:
        attemps += 1

if attemps == 3:
    print("acces denied")
