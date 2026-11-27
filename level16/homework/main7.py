#9) შექმენით პროგრამა რომელშიც მომხმარებელმა უნდა შეიყვანოს რიცხვები, სანამ უარყოფითს არ შეიყვანს. დაბეჭდეთ შეყვანილი ლუწი და კენტი რიცხვების რაოდენობა გამოიყენეთ პირობითი განცხადებები
total = 0

while True :
    number = int(input("enter a number:"))

    if number < 0:
        break
    elif number > 0:
        total += number
print("sum:", total)