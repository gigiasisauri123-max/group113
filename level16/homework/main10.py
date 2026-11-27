#12) მომხმარებელს შემოაყვანინეთ წინადადება, შემდეგ for ციკლისა და პირობითი განცხადებების საშვალებით დაბეჭდეთ ჯერ ხმოვნების, შემდეგ კი თანხმოვნების რაოდენობა (ხმოვნებად ჩათვალეთ სიმბოლოები: a, e, i, o, u ხოლო სხვა ყველა თანხმოვნად)
text = input("Enter a sentance")

vowels = 0
consonants = 0

for letter in text:
    if letter . lower() in "aeiou":
        vowels += 1
    elif letter . isalpha():
        consonants += 1
print("Vowels:", vowels)
print("Consonants:", consonants)