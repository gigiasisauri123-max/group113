#13) მომხმარებელს შემოატანინეთ რიცხვი. თუ რიცხვი დადებითია, შეამოწმეთ შიგნით მეორე if-ით არის თუ არა ლუწი, თუ ლუწია დაბეჭდეთ "Positive and even", თუ არა "Positive and odd". ხოლო თუ რიცხვი უარყოფითია, შეამოწმეთ მეორე if-ით არის თუ არა 10-ზე ნაკლები, თუ ნაკლებია დაბეჭდეთ "Negative and small", სხვა შემთხვევაში "Negative and large"
number = int(input("enter a number:"))

if number > 0:
    if number % 2 == 0:
        print("possive and even")
    else:
        print("positive and odd")
elif number < -10:
    print("negative and small")
else:
    print("negative and large")