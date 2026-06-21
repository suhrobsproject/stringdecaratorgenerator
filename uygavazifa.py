# stiring 37 
# import re
# import time

# s1 = 'salom python yaxshi til hamma organsin til'
# s2 = 'til'
# s3 = 'language'

# index = (i.start() for i in re.finditer(s2,s1) )


# def deco(func):
#     def wrapper(a):
#         wrapper.count +=1 
#         start = time.time()
#         natija = func(a)
#         end = time.time()
#         print(f"Funksiya ishlash vaqti: {end - start}")
#         print(f"funksiya {wrapper.count} marta chaqirildi")
#         return natija
#     wrapper.count = 0
#     return wrapper


# @deco
# def almash(a):
#     return s3.join(a.rsplit(s2, 1))


# print(almash(s1))
# print(almash(s1))

# print(next(index))
# print(next(index))


# string 38 

# import re
# import time

# s1 = 'salom python yaxshi til hamma organsin til'
# s2 = 'til'
# s3 = 'language'

# index = (i.start() for i in re.finditer(s2,s1) )


# def deco(func):
#     def wrapper(a):

#         start = time.time()
#         natija = func(a)
#         end = time.time()
#         almashish_soni = a.count(s2)
#         print(f"Almashish soni: {almashish_soni}")
#         print(f"Funksiya ishlash vaqti: {end - start}")

#         return f"yangi satr uzunligi {len(natija)}"
#     wrapper.count = 0
#     return wrapper


# @deco
# def almash(a):
#     return s1.replace(s2, s3)


# print(almash(s1))
# print(almash(s1))

# print(next(index))
# print(next(index))



# String 39
# import re
# import time

# matn = 'Salom bugun darsga qatnashamiz'

# index = (i.start() for i in re.finditer(' ', matn))


# def decarator(func):
#     def wrapper(matn):
#         start = time.time()
#         natija = func(matn)
#         end = time.time()
#         print(f"Funksiya bajarilish vaqti: {end - start}")
#         return f"Ajratib olingan belgilar soni: {natija}, {len(natija)}"
#     return wrapper

# @decarator
# def chiqar(matn):
#     return '' if matn == ' ' else matn.split()[1]
    

# print(chiqar(matn))
# print(next(index))


# String 40

# import re
# import time

# matn = 'Salom bugun darsga qatnashamiz'

# index = (i.start() for i in re.finditer(' ', matn))


# def decarator(func):
#     def wrapper(matn):
#         start = time.time()
#         natija = func(matn)
#         end = time.time()
#         print(f"Funksiya bajarilish vaqti: {end - start}")
#         return f"Ajratib olingan belgilar soni: {natija}, {len(natija)}"
#     return wrapper

# @decarator
# def chiqar(matn):
#     return '' if matn == ' ' else ' '.join((matn.split()[1:-1]))
    

# print(chiqar(matn))
# print(next(index))


# String 41

# import time

# matn = 'Probel bilan ajratilgan ozbekcha sozlardan iborat satr berilgan'

# generator_bitta = (i for i in matn.split())

# def decorator(func):
#     def wrapper(matn):
#         start = time.time()
#         a = func(matn)
#         end = time.time()
#         return f"Funksiya bajarilishi uchun ketgan vaqt: {end - start}\nTopilgan so'zlar soni: {a}"
#     return wrapper
# @decorator
# def topish(matn):
#     return f"Satrdagi so'zar soni: {len(matn.split())}"


# print(topish(matn))


# string 42

# matn = "AZIZA VA AKFA ISHLAB CHIQARISH KORXONASI"

# def decorator(func):
#     def wrapper(matn):
#         natija = func(matn)
#         print(f"Shartga mos kelgan so'zlar soni: {natija}")
#         return natija
#     return wrapper


# @decorator
# def vazifa(matn):
    
#     gen = (soz for soz in matn.split())
#     sanoq = 0
#     for soz in gen:
        
#         if soz[0] == soz[-1]:
#             sanoq += 1
#     return sanoq

# vazifa(matn)

# String 43

# matn = "BU YERDA KATTA VA KICHIK SOZLAR BOR"


# def decorator(func):
#     def wrapper(matn):
#         mos_soni, jami_soni = func(matn)
#         print(f"Shartga mos so'zlar soni: {mos_soni}")
#         print(f"Tekshirilgan jami so'zlar soni: {jami_soni}")
#         return mos_soni
#     return wrapper


# @decorator
# def vazifa(matn):
#     gen = (soz for soz in matn.split())
#     mos_soni = 0
#     jami_soni = 0
#     for soz in gen:
#         jami_soni += 1
#         if 'A' in soz:
#             mos_soni += 1
#     return mos_soni, jami_soni

# vazifa(matn)

# String 44

# matn = "ALBATTA BARAKA KELAJAKDA ALMASHADI"


# def decorator(func):
#     def wrapper(matn):
#         natija = func(matn)
#         print(f"Mos kelgan elementlar soni: {natija}")
#         return natija
#     return wrapper


# @decorator
# def vazifa(matn):
#     gen = (soz for soz in matn.split())
#     sanoq = 0
#     for soz in gen:
        
#         if soz.count('A') == 3:
#             sanoq += 1
#     return sanoq

# vazifa(matn)


# 45 - string


# matn = "Probel bilan ajratilgan ozbekcha sozlardan iborat satr"


# def decorator(func):
#     def wrapper(matn):
#         natija = func(matn)
#         print(f"Eng qisqa so'z uzunligi: {natija}")
#         return natija
#     return wrapper


# @decorator
# def vazifa(matn):
#     gen = (soz for soz in matn.split())

#     eng_qisqa = min((len(soz) for soz in gen))
#     return eng_qisqa

# vazifa(matn)


# String 46

# matn = "Probel bilan ajratilgan ozbekcha sozlardan iborat satr"


# def decorator(func):
#     def wrapper(matn):
#         natija = func(matn)
#         print(f"Eng uzun so'z uzunligi: {natija}")
#         return natija
#     return wrapper

#generator
# gen = (soz for soz in matn.split())

# @decorator
# def vazifa(matn):
#     gen = (soz for soz in matn.split())
    
#     eng_uzun = max((len(soz) for soz in gen))
#     return eng_uzun

# vazifa(matn)


matn = "Probel bilan ajratilgan ozbekcha sozlar"


def decorator(func):
    def wrapper(matn):
        natijaviy_satr, soz_soni = func(matn)
        print(f"Natijaviy satr uzunligi: {len(natijaviy_satr)}")
        print(f"So'zlar soni: {soz_soni}")
        
        print(f"Natija: {natijaviy_satr}")
        return natijaviy_satr
    return wrapper


@decorator
def vazifa(matn):
    
    gen = list(soz for soz in matn.split())     
    yangi_satr = ".".join(gen)
    
    return yangi_satr, len(gen)

vazifa(matn)