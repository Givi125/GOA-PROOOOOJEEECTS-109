# დავალება 1 — დადებითი და უარყოფითი რიცხვი
# შექმენით ცვლადი number და მიანიჭეთ მას ნებისმიერი 
# რიცხვითი მნიშვნელობა.

number= int(input('enter any number: '))



# პროგრამამ უნდა განსაზღვროს:
# თუ რიცხვი დადებითია, დაბეჭდოს Positive.
# თუ რიცხვი უარყოფითია, დაბეჭდოს Negative.
# თუ რიცხვი ნულის ტოლია, დაბეჭდოს Zero.

if number >= 0:
    print('number is positive')
if number < 0:
    print('number is negative')
if number == 0:
    print('zero')

# დავალება 2 — ასაკის შემოწმება

# შექმენით ცვლადი age და მიანიჭეთ ასაკი.
# თუ ასაკი 18 ან მეტია, დაბეჭდეთ Adult.
# სხვა შემთხვევაში დაბეჭდეთ Minor.


age = float(input('enter your age: '))

if age >= 18:
    print('you are an adult')
else:
    print('you are a minnnnnooooor')

# დავალება 3 — ქულების სისტემა
# შექმენით ცვლადი grade და მიანიჭეთ ქულა 0-დან 100-მდე.

grade= float(input('enter your grade: '))

# პროგრამამ უნდა განსაზღვროს შეფასება:
# 90-100 — A
# 80-89 — B
# 70-79 — C
# 60-69 — D
# 0-59 — F
# გაითვალისწინეთ არასწორი ქულაც.

if grade >= 90:
    print('A')
elif grade >= 80:
    print('b')
elif grade >= 70:
    print('c')
elif grade >= 60:
    print('d')
elif grade >=0:
    print('you are a dumbass,FFFFFF')
else:
    print('that is impossible!')




# პროგრამამ უნდა დაბეჭდოს შესაბამისი კვირის დღე:
# 1 — Monday
# 2 — Tuesday
# 3 — Wednesday
# 4 — Thursday
# 5 — Friday
# 6 — Saturday
# 7 — Sunday
# თუ შეყვანილი რიცხვი 1-ზე ნაკლები ან 7-ზე მეტია, დაბეჭდოს Invalid day.

day = int(input('enter the day: '))

if day ==1:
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
    print('saturday')
elif day == 7:
    print('sunday')
else:
    print('invalid day')

# მომხმარებელმა შეიყვანოს პროდუქტის საწყისი ფასი.

price= float(input('enetr products price: '))
# პროგრამამ უნდა განსაზღვროს ფასდაკლება:
# თუ ფასი 500 ლარზე მეტია, ფასდაკლება არის 20%.
# თუ ფასი 200-დან 500 ლარამდეა, ფასდაკლება არის 10%.
# თუ ფასი 200 ლარზე ნაკლებია, ფასდაკლება არ მოქმედებს.

if price > 500:
    print('20% off')
elif price >= 200:
    print('10% off')
elif price < 200:
    print('go get a job cuz there is no discount')

# მომხმარებელმა შეიყვანოს მთელი რიცხვი.
num=int(input('enter an integer number: '))

# პროგრამამ უნდა განსაზღვროს:
# თუ რიცხვი ლუწია — Even.
# თუ რიცხვი კენტია — Odd.
# გამოიყენეთ % ოპერატორი.

if num % 2 == 0:
    print('even number')
else:
    print('odd number')