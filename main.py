#1.file yaratib, unga foydalanuvchidan kiritilgan matnni yozish. 
# 2.filedan o‘qib, undagi matnni katta harflarga o‘girish.
#  3.filega 5 ta qator yozish va ularni ro‘yxat shaklida o‘qish. 
# 4.filedagi matnni boshidan o‘qib, faqat uzunligi 5 dan katta so‘zlarni chiqarish. 
# 5.Mavjud filega yangi ma’lumot qo‘shish va uni qayta o‘qish.
#1
text = input("Sozni kiriting: ")
file = open("malumot.txt", "w")
file.write(text)
file.close()
#2
fayl = open("data.txt", "r")
txt = fayl.read()
print(txt.upper())
fayl.close()
#3
file = open("data.txt", "w")
for i in range(5):
    str = input("Soz kiriting: ")
    file.write(str)
file.close()
#4
text = open("data.txt", "r")
soz = text.read()
for i in text:
    if len(i) > 5:
        print(i)
text.close()
#5
new = input("filega yangi text qo'shing: ")
file = open("data.txt", "a")  
file.write(new)

file.close()
