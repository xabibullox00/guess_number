from random import randint

secret_number = randint(1,10)


while True:
    son = int(input("Man bitta son o'yladim 1 dan 10 gacha, siz uni topishingiz kerak: "))
    if son == secret_number:
        print("Ma-Ma, Malades, topdiz!✅," \
        "Hisobingizda 10.000.000uzs")
        break
    else:
        print(f"Hato❌, o'ylagan sonim {secret_number} edi.")