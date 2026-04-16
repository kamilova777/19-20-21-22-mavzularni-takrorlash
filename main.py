# # Takrorlash
#
# # 19-dars Amaliyot
# # 1-masala
# ism=input("Ismingizni kiriting: ")
# yosh=int(input("Yoshingizni kiriting: "))
# def tugilgan_yil(yosh):
#     yil=2026-yosh
#     print(f"{yil}-yilda tug'ilgansiz.")
#
# tugilgan_yil(yosh)
#
# # 2-masala
# son=int(input("Istalgan son kiriting: "))
# def kub_kvadrat(son):
#     print(f"{son} ning kubi {son**3} ga teng.")
#     print(f"{son} ning kvadrati {son**2} ga teng.")
#
# kub_kvadrat(son)
#
# # 3-masala
# son=int(input("Istalgan son kiriting: "))
# def juft_toq(son):
#     if son%2==0:
#         print(f"{son}-juft son!")
#     elif son%2!=0:
#         print(f"{son}-toq son")
#
# juft_toq(son)
#
# # 4-masala
# son1=int(input("Birinchi sonni kiriting: "))
# son2=int(input("Ikkinchi sonni kiriting: "))
#
# def kattasi(son1,son2):
#     if son1>son2:
#         print(f"{son1} soni {son2} sonidan katta.")
#     elif son1<son2:
#         print(f"{son2} soni {son1} sonidan katta.")
#     else:
#         print("Sonlar teng.")
# kattasi(son1,son2)
#
# # 5-masala
# x=int(input("Birinchi sonni kiriting: "))
# y=int(input("Ikkinchi sonni kiriting: "))
#
# def x_y(x,y):
#     print(x**y)
#
# x_y(x,y)
#
# # 6-masala
# x=int(input("Birinchi sonni kiriting: "))
# y=int(input("Ikkinchi sonni kiriting: "))
#
# def x_y(x,y=2):
#     print(x**y)
#
# x_y(x,y)
#
# # 7-masala
# son=int(input("Istalgan son kiriting: "))
# def bolinish_alomati(son):
#   for i in range(2,10+1):
#     if son%i==0:
#         print(f"{son} soni {i} ga qoldiqsiz bo'linadi.")
# bolinish_alomati(son)

# 20-mavzu

# Amaliyot
# # 1-masala
# def foidalanuvchi(ism,familiya,tugilgan_yil,email=None,tel=None):
#     """Foidalanuvchi haqida ma'lumot qaytaruvchi funksiya"""
#     foidalanuvchi={
#         "ism":ism,
#         "familiya":familiya,
#         "tugilgan_yil":tugilgan_yil,
#         "email":email,
#         "tel":tel
#     }
#     return foidalanuvchi


# foidalanuvchi1=foidalanuvchi("maftuna","kamilova",2000,"maftuna@gmail.com","901234567")
# print(foidalanuvchi1)


# 2-masala
# while True:
#     foidalanuvchilar=[]
#     print("\nFoydalanuvchi haqida ma'lumot kiriting: ")
#     ism=input("Ismi: ")
#     familiya=input("Familiyasi: ")
#     tugilgan_yil=input("Tugilgan yili: ")
#     email=input("Email manzili: ")
#     tel=input("Telefon raqami: ")
#     foidalanuvchi_info=foidalanuvchi(ism,familiya,tugilgan_yil,email,tel)
#     foidalanuvchilar.append(foidalanuvchi_info)
#     javob=input("Yana ma'lumot qo'shasizmi? (yes/no): ")
#     if javob=="no":
#         break
# print("Foydalanuvchilar ro'yxati: ")
# for i in range(len(foidalanuvchilar)):
#     print(f"{i+1}. {foidalanuvchilar[i]['ism']} {foidalanuvchilar[i]['familiya']}",end="")
#     print(f" ({foidalanuvchilar[i]['tugilgan_yil']})",end="")
#     if foidalanuvchilar[i]['email']:
#         print(f" - {foidalanuvchilar[i]['email']}",end="")
#     if foidalanuvchilar[i]['tel']:
#         print(f" - {foidalanuvchilar[i]['tel']}",end="")

# # 3-masala
# def son(a,b,c):
#     sonlar=[a,b,c]
#     print(max(sonlar))

# son(5,10,3)


# 4-masala
# def aylana_info_yasa(radius):
#     radius = float(radius)

#     aylana_info = {
#         "radius": radius,
#         "diametr": 2 * radius,
#         "perimetr": 2 * 3.14 * radius,
#         "yuzi": 3.14 * radius ** 2
#     }

#     return aylana_info


# # foydalanuvchidan olish
# r = input("Doiraning radiusini kiriting: ")
# aylana = aylana_info_yasa(r)

# print(aylana)


# 21-mavzu


# Amaliyot

# # 1-masala
# def katta_harf(ismlar):
#     for ism in range(len(ismlar)):
#         ismlar[ism] = ismlar[ism].title()
#     return ismlar

# ismlar = ['ali', 'vali', 'hasan', 'husan']
# katta_harf(ismlar)
# print( ismlar)

# # 2-masala
# yangi_ismlar=katta_harf(ismlar[:])
# print(ismlar)
# print(yangi_ismlar)

# 3-masala
# def bahola(ismlar):
#     baholar = {}
#     for ism in ismlar:
#         baho = input(f"Talaba {ism.title()}ning bahosini kiriting: ")
#         baholar[ism] = baho
#     return baholar

#
# 22-mavzu
# Amaliyot

# 1-masala

# def kopaytiradigan_function(*sonlar):
#     kopaytirma = 1
#     for son in sonlar:
#         kopaytirma = kopaytirma * son
#     return kopaytirma
#
#
# print(kopaytiradigan_function(4, 3, 2, 1))
#
#
# # 2-masala
#
# def talabalar_malumoti(ism, familiya, **malumotlar):
#     malumotlar["ism"] = ism
#     malumotlar["familiya"] = familiya
#     return malumotlar
#
#
# talaba1 = talabalar_malumoti("Maftuna", "Kamilova", yosh=15)
# talaba2 = talabalar_malumoti("Diyora", "Baxtiyarova")
#
# print(talaba1)
# print(talaba2)
