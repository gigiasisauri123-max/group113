#6) შექმენით სია names = ["Luka", "Giorgi", "Nika", "Ana", "Mari"], მომხმარებელს შემოატანინეთ თავისი სახელი, დაადეკლარირეთ ცვლადი name_found რომლის საწყისი მნიშვნელობა იქნება False, for ციკლისა და პირობითი განცხადების საშუალებით შეამოწმეთ არის თუ არა მომხმარებლის სახელი სიაში, თუ არის შეცვალეთ name_found ცვლადის მნიშვნელობა True-ით, საბოლოოდ თუ სახელი მოიძებნა დაბეჭდეთ "Welcome", წინააღმდეგ შემთხვევაში "Name not found"
names = ["Luka", "Giorgi", "Nika", "Ana", "Mari"]
name_found = False
user_name = input("Enter your name: ")
for name in names:
    if name == user_name:
        name_found = True
        break
if name_found:
    print("Welcome")
else:
    print("Name not found")