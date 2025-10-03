input("son kiriting")
input("ikkinchi sonni kirirting")

son1 = float(input("1 sonni kiriting: "))
son2 = float(input("2 sonni kiriting: "))
amal = input("Amal turini kiriting (+, -, *, /): ")
if amal == "+":
    natija = son1 + son2
elif amal == "-":
    natija = son1 - son2
elif amal == "*":
    natija = son1 * son2
elif amal == "/":
    if son2 != 0:
        natija = son1 / son2
    else:
        print("Amal notogri")