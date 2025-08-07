#brinchi
son1 = float(input("1-sonni kiriting: "))
son2 = float(input("2-sonni kiriting: "))

if son1 > 0 and son2 > 0:
    print("Har ikkala son ham musbat.")
else:
    print("Kamida bittasi musbat emas.")



#ikkinch
yosh = int(input("Yoshingizni kiriting: "))

if yosh < 0:
    print("Noto‘g‘ri yosh kiritildi.")
elif yosh < 18:
    print("Siz kichik yoshdagilarga mansubsiz.")
elif yosh < 65:
    print("Siz kattalar guruhiga mansubsiz.")
else:
    print("Siz keksalar guruhiga mansubsiz.")



#uchinchi
a = float(input("1-sonni kiriting: "))
b = float(input("2-sonni kiriting: "))
c = float(input("3-sonni kiriting: "))

if a >= b and a >= c:
    print(f"Eng katta son: {a}")
elif b >= a and b >= c:
    print(f"Eng katta son: {b}")
else:
    print(f"Eng katta son: {c}")



#Tortinchi

bah1 = int(input("1-bahoni kiriting: "))
bah2 = int(input("2-bahoni kiriting: "))
bah3 = int(input("3-bahoni kiriting: "))

# and, or, not ishlatib eng yuqorisini aniqlaymiz
if (bah1 >= bah2) and (bah1 >= bah3):
    print(f"Eng yuqori baho: {bah1}")
elif (bah2 >= bah1) and (bah2 >= bah3):
    print(f"Eng yuqori baho: {bah2}")
else:
    print(f"Eng yuqori baho: {bah3}")



#beshinchi

t_login = "admin"
t_parol = "12345"

login = input("Loginni kiriting: ")
parol = input("Parolni kiriting: ")

if login == t_login and parol == t_parol:
    print("Tizimga muvaffaqiyatli kirdingiz.")
else:
    print("Login yoki parol noto‘g‘ri!")
