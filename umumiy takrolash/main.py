# # # 1-misol. A
# # # class student:
# # #     def __init__(self, password):
# # #         self.__password = password
# # #     def check_password(self, password):
# # #         return self.__password == password
# # #
# # #
# # # men = student("1234")
# # # print(men.check_password("1234"))
# # # print(men.check_password("0000"))
# # # 1- misol B
# # class Mashina:
# #     def move(self):
# #         print("Transport harakatlanmoqda")
# #
# # class Electromobil(Mashina):
# #     def charge(self):
# #         print("Mashina quvvatlanmoqda")
# #
# # class Motosikl(Mashina):
# #     def wheelie(self):
# #         print("Mototsikl g‘ildirakni ko‘tardi")
# #
# #
# # mashina = Electromobil()
# # mashina.move()
# # mashina.charge()
# #
# #
# # mototsikl = Motosikl()
# # mototsikl.move()
# # mototsikl.wheelie()
# # 1 -misol. C
# # class Shape:
# #     def area(self):
# #         return 5 + 10
# #
# # class Circle(Shape):
# #     def area(self):
# #         return 3.14 * 5 * 5
# #
# # class Rectangle(Shape):
# #     def area(self):
# #         return 4 * 6
# #
# #
# # shapes = Shape()
# # print(shapes.area())
# # cirle = Circle()
# # print(cirle.area())
# # rectangle = Rectangle()
# # print(rectangle.area())
# class Email:
#     def __init__(self, yuboruvchi, qabul_qiluvchi, sarlavha, matn):
#         self.yuboruvchi = yuboruvchi
#         self.qabul_qiluvchi = qabul_qiluvchi
#         self.sarlavha = sarlavha
#         self.matn = matn
#         self.oqildi = False
#
#     def belgila_oqilgan(self):
#         self.oqildi = True
#
#     def yubor(self):
#         print(f"Xat {self.qabul_qiluvchi} ga yuborildi.")
#
#     def yonaltir(self, yangi_qabul_qiluvchi):
#         print(f"Xat {yangi_qabul_qiluvchi} ga yo‘naltirildi.")
# import random
#
#
#
#
#
#
# class Qoshiq:
#     def __init__(self, nomi):
#         self.nomi = nomi
#         self.qoshiqlar = []
#
#     def qoshiq_qosh(self, qoshiq):
#         self.qoshiqlar.append(qoshiq)
#
#     def qoshiq_ochir(self, qoshiq_nomi):
#         if qoshiq_nomi in self.qoshiqlar:
#             self.qoshiqlar.remove(qoshiq_nomi)
#
#     def aralashtir(self):
#         random.shuffle(self.qoshiqlar)
#
#
#
#
#
#
# class Vazifa:
#     def __init__(self, nomi, tavsif, muddati):
#         self.nomi = nomi
#         self.tavsif = tavsif
#         self.bajarildimi = False
#         self.muddati = muddati
#
#     def belgilash_bajarildi(self):
#         self.bajarildimi = True
#
#     def yangi_muddat(self, yangi_sana):
#         self.muddati = yangi_sana
#
#
#
#
#
# import math
#
# class Nuqta:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y
#
#     def masofa(self, boshqa_nuqta):
#         return math.sqrt((self.x - boshqa_nuqta.x)**2 + (self.y - boshqa_nuqta.y)**2)
#
#
#
#
#
#
#
#
#
#
# class AqlliChiroq:
#     def __init__(self, yoruglik=50, rang="oq"):
#         self.yoqilganmi = False
#         self.yoruglik = yoruglik
#         self.rang = rang
#
#     def yoq_ochir(self):
#         self.yoqilganmi = not self.yoqilganmi
#
#     def yoruglik_ornat(self, qiymat):
#         if 0 <= qiymat <= 100:
#             self.yoruglik = qiymat
#
#     def rang_ozgartir(self, yangi_rang):
#         self.rang = yangi_rang








































































































