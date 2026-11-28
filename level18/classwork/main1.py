#2) მოხმარებელს კითხეთ წინადადება, შემდეგ ჩააწერინეთ ის ასოები რომლის დათვლაც სურს. ამის შემდეგ კი ორმარგი ციკლის მეშვეობით ჯერ განიხილეთ წინადადება და წინადადები თითოეული ასო რომ შეადაროთ ყოველ დასათათვლელ ასოს გამოიყენეთ ორმაგი ციკლით
sentence = input("enter sentence:")
letter= input("enter letters to count:")

count = 0
for char in sentence:
    for letters in letter:
        if char == letters:
            count += 1
print(f"count:{letter}")