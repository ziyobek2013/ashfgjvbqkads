numbers = int(input("1 chi raqamni kiriting: "))
numbers2 = int(input("2 xhi raqamni kiriting: "))
amal = input("Amal turini kiritng")

if amal == "qoshish":
    if numbers2 <= 100 or numbers <= 100:
        try:
            print(numbers + numbers2 )
        except:
            print("Kiritgan raqamingiz cheklovdan oshib ketdi")
elif amal == "ayirish":
    if numbers2 <= 100 or numbers <= 100:
        try:
            print(numbers - numbers2 )
        except:
            print("Kiritgan raqamingiz cheklovdan oshib ketdi")
elif amal == "kopaytirish":
    if numbers2 <= 100 or numbers <= 100:
        try:
            print(numbers * numbers2 )
        except:
            print("Kiritgan raqamingiz cheklovdan oshib ketdi")
elif amal == "bolish":
    if numbers2 <= 100 or numbers <= 100:
        try:
            print(numbers / numbers2)
        except:
            print("Kiritgan raqamingiz cheklovdan oshib ketdi")
elif amal == "ayirish":
    if numbers2 <= 100 or numbers <= 100:
        try:
            print(numbers - numbers2)
        except:
            print("Kiritgan raqamingiz cheklovdan oshib ketdi")
