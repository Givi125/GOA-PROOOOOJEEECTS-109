# #integer-არის მთელი რიცხვი მაგ 12 24 123654165243615246531 და აშ
# #string-ინფორმაცია რომელიც ბრჭყალებშ იწერება '' "",მაგ: 'გივი' 'ნიკა' 'ჰიდროელექტროსადგური"
# #float-ათწილადი რიცხვი,მაგ: 2.5 12.5 15423654126758753761547658127365487162.324761524367541753 და აშ
# #boolean-ჭეშმარიტი ან მცდარი, მაგ თუ დავწერთ print(10==10) ტერმინალი გამოიტანს true-ს,თუ დავწერთ
# #მაგ print(12==6542753725367254) ტერმინალ გამოიტანს false-ს

# 1. შექმენი ცვლადი და შეინახე მასში შენი ასაკი. გამოიყენე შედარების ოპერატორები და შეამოწმე, 
# არის თუ არა შენი ასაკი 15-ზე მეტი, 18-ზე ნაკლები ან 17-ის ტოლი.

age=12
print(age>15 and age<18 and 12==17 )

# 2. შექმენი 4 ცვლადი, შეინახე მათში 4 სხვადასხვა რიცხვი და გამოთვალე მათი ჯამი და საშუალო არითმეტიკული.

num=10
num2=20
num3=30
num4=12735172645168472398492873
print((num+num2+num3+num4)/4)

# 3. შექმენი 3 ცვლადი და შეინახე მათში 3 სხვადასხვა სპორტის სახელი.
#  კონკატენაციის გამოყენებით დაბეჭდე ისინი ერთ წინადადებად.

spilo='football '
spilo2='basketball '
spilo3='baseball '
print(spilo+spilo2+spilo3)

# 4. შექმენი 2 ცვლადი: age და height. გამოიყენე and ოპერატორი და შეამოწმე,
#  არის თუ არა ასაკი 16-ზე მეტი და სიმაღლე 170-ზე მეტი.

age=12
height=210#kilometri
print(age>16 and height<170)

# 5. შექმენი 2 ცვლადი: money და price. გამოიყენე or ოპერატორი და შეამოწმე,
#  არის თუ არა თანხა 100 ლარზე მეტი ან პროდუქტის ფასი 50 ლარზე ნაკლები.

money=1235176253715275317257615375127635#ქვინტრილიონი კვადრატული დოლარი 
price=2
print(money>100 or price<50)

# 6. შექმენი 5 ცვლადი, შეინახე მათში 5 სხვადასხვა პროდუქტის ფასი
#  და გამოთვალე მათი საშუალო არითმეტიკული.

price=12
price2=24
price3=36
price4=48
price5=96
print((price+price2+price3+price4+price5)/5)

# 7. შექმენი 3 ცვლადი და შეინახე მათში 3 სხვადასხვა ცხოველის სახელი.
#  კონკატენაციის გამოყენებით დაბეჭდე ისინი ერთ წინადადებად.

sporti='spilo '
sporti2='ofofi '
sporti3='nigerozavri'
print(sporti+sporti2+sporti3)

# 8. შექმენი 3 ცვლადი: math, english და programming. შეინახე მათში სხვადასხვა ქულები.
#  გამოიყენე and ოპერატორი და შეამოწმე, არის თუ არა სამივე ქულა 80-ზე მეტი.

math=2
english=1
programming=512436514263514652346152316324145234#კვინტილიონი კვადრატული ქულა
print(math>80 and english>80 and programming>80)

# 9. შექმენი 3 ცვლადი: temperature, rain და wind. გამოიყენე or ოპერატორი და შეამოწმე,
#  არის თუ არა ტემპერატურა 30-ზე მეტი, წვიმის მაჩვენებელი 20-ის ტოლი ან ქარის მაჩვენებელი 15-ზე ნაკლები.

temperature=29
rain=20
wind=130
print(temperature>30 or rain==20 or wind<15)

# 10. შექმენი 4 ცვლადი და შეინახე მათში 4 სხვადასხვა რიცხვი.
#  შექმენი 4 ლოგიკური გამოსახულება and და or ოპერატორების გამოყენებით
#  და დაბეჭდე თითოეული გამოსახულების შედეგი.
num=10
num2=20
num3=30
num4=40
print(num<num2 and num>num3) #false
print(num==num2 or num4>num3)#true
print(num==num3 and num4<num)#false
print(num4==num2 or num3<num2)#false


# 11. შექმენი 3 ცვლადი: age, money და student.
#  გამოიყენე ორივე ლოგიკური ოპერატორი (and, or) და შეადგინე 5
#  განსხვავებული პირობა, რომელთა შედეგებიც იქნება True ან False.

age=12
money=123541625346
student=7
print(age==money and age<money)#false
print(age<money or student==age)#true
print(student==age and age>student)#false
print(age>student or age>money)#true
print(age>money and age==money)#false

# 12. შექმენი 5 ცვლადი და შეინახე მათში 5 სხვადასხვა რიცხვი.
#  შეადგინე 5 ლოგიკური გამოსახულება, რომლებშიც გამოიყენებ შედარების ოპერატორებს,
#  and-სა და or-ს ერთად.

num=10
num2=20
num3=30
num4=40
num5=50
print(num==num2 and num<num2)#false
print(num2>=num3 or num3<=num2)#false
print(num3!=num4 and num4<num3)#false
print(num4>=num5 or num5!=num4)#true
print(num5==num and num<num5)#false