# 2) მომხმარებელს შემოაყვანიეთ რაიმე რიცხვი(მთელი/ათწილადი);
#  შეამოწმეთ ეს რიცხვი - 
# --> თუ დადებითია დაპრინტეთ 'ეს რიცხვი დადებითი რიცხვია'
# --> თუ უარყოფითია დაპრინტეთ 'ეს რიცხვი უარყოფითი რიცხვია'
# --> თუ ნულია დაპრინტეთ 'ეს რიცხვი ნულია'

num=float(input('enter any number: '))

if num > 0:
    print('ეს რიცხვი დადებითი რიცხვია')
elif num < 0:
    print('ეს რიცხვი უარყოფითი რიცხვია')
else:
    print('ეს რიცხვი ნულია')

# 3) მომხმარებელს შემოაყვანიეთ თავისი ასაკი:
# 0–12 წლის ასაკი --> დაპრინტეთ 'ბავშვი ხარ'
# 13-19 წლის ასაკი --> დაპრინტეთ 'მოზარდი/თინეიჯერი ხარ'
# 20-64 წლის ასაკი --> დაპრინტეთ 'ზრდასრული ხართ'
# 65-120 წლის ასაკი --> დაპრინტეთ 'ხანში შესული ხართ'
# 120 და ზემოთ --> დაპრინტეთ 'გურუ ან ჯადოქარი'
# თუ შემოყვანილი ასაკი უარყოფითია --> დაპრინტეთ 'არასწორი ინფო'

age = int(input('enter your age: '))

if age >= 0:
    print('you are a baby')
elif age >= 13:
    print('you are a teenager')
elif age >= 20 :
    print('you are an adult')
elif age >= 65:
    print('you are old asf')
elif age > 120:
    print('are you a witch??')
elif age < 0:
    print('false info lil bro')

# 4) მომხმარებელს შემოატანიეთ სამი რიცხვი(მთელი/ათწილადი)
#  და ამ სამი რიცხვთაგან დაბეჭდეთ უდიდესი

num1=float(input('enter first number: '))
num2=float(input('enter second number: '))
num3=float(input('enter third number: '))

if num1 > num2 and num1 > num3:
    print(num1,'is the largest number')
elif num2 > num1 and num2 > num3:
    print(num2,'is the largest number')
else:
    print(num3,"is the largest number")

# 5) შემოატანიეთ მომხმარებელს რიცხვი 1-დან 7-ჩათვლით
# თუ 1 --> დაპრინტეთ 'ორშაბათი'
# თუ 2 --> დაპრინტეთ 'სამშაბათი'
# თუ 3 --> დაპრინტეთ 'ოთხშაბათი'
# თუ 4 --> დაპრინტეთ 'ხუთშაბათი'
# თუ 5 --> დაპრინტეთ 'პარასკევი' 
# თუ 6 --> დაპრინტეთ 'შაბათი'
# თუ 7 --> დაპრინტეთ 'კვირა' 
# სხვა დანარჩენი --> 'არ ვიცი ეგ რა დღეა'

print('monday = 1,tuesday = 2 and so on.')
day=int(input('enter the day:'))

if day == 1:
    print('monday')
elif day == 2:
    print('tuesday')
elif day == 3:
    print('wednesday')
elif day == 4:
    print('thursday')
elif day == 5:
    print('friday')
elif day == 6:
    print('sunday')
elif day == 7:
    print('saturday')
else:
    print('idk what day is it')

# 6) მომხმარებელს შემოატანინეთ რიცხვი,
#  თუ ის მეტია 50-ზე დაბეჭდეთ ეს 
# რიცხვი გამრავლებული 5-ზე, სხვა შემთხვევაში 
# დაბეჭდეთ ეს რიცხვი კვადრატში.

num = float(input('enter any number: '))

if num > 50:
    print(num * 5)
else:
    print(num* num)

# 7) მომხმარებელს შემოატანინეთ პაროლი
#  თუ ის უდრის მაგალითად "goa123"-ს 
# დაბეჭდეთ "Password is correct!",
#  სხვა შემთხვევაში დაბეჭდეთ "Incorrect password!"

ps= str(input('enter the password: '))

if ps == 'givizangia123':
    print('password is correct!')
else:
    print('password is incorrect!')

# 8) მომხმარებელს შემოატანინეთ რიცხვი და დაბეჭდეთ
#  1-დან შემოტანილის ჩათვლით ყველა რიცხვის ჯამი.

num=float(input('enter any number: '))

print(((num *(num+1))//2))




