balance = 72 

for i in range(2):
    amount = int(input("enter amount:"))

    if amount <= 0:
        print("not enought balance")
    else:
        balance = balance - amount - 4
print("current balance:", balance)

#თუ ჯერ შევიყვნთ 20-ს მაშინ 72 - 20  -4 = 48  current balance: 48 ასე დაიბეჭდება
#თუ მეორე მცდელობისას შევიყვანთ 48-ს მაშინ 48 - 48 - 4 = -4 current balance: -4 ასე დაიბეჭდება