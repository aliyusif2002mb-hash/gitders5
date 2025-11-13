from calcul import toplama,çıxma,vurma,bölmə
emel = input("Əməliyyatı daxil edin (+, -, *, /): ")
a = float(input("Birinci ədədi daxil edin: "))
b = float(input("İkinci ədədi daxil edin: "))


if emel == "+":
    print("Cavab:", toplama(a,b))
elif emel == "-":
    print("Cavab:", çıxma(a,b))
elif emel == "*":
    print("Cavab:", vurma(a,b))
elif emel == "/":
    print("Cavab:", bölmə(a,b))
else:
    print("Ədəd və əməllərdən başqa heçnə olmaz!")