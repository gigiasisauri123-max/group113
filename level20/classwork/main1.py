#2) გაქვთ სია რომელშიც მოცემულია 40-იდან 50-მდე რიცხვები. თქვენ მოხმარებელს ეკითხებით საიძიებელ ელემენტს, ამოცანაა დაუბეჭდოთ სიაში საძიებელი ელემენტის ინდექსი. თუ ასეთ საერთოდ ვერ იპოვეთ მაშინ დაუბეჭდეთ -1
numbers = [40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50]
search_element = int(input("enter element: "))
for index, element in enumerate(numbers):
    if element == search_element:
        print(index)
        break
    else:
        print(-1)
