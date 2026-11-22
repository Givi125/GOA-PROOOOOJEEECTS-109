print('this is a calculator!')
print('To select your equation,type:1 for -,2 for +,3 for *,4 for /')
selection=float(input('enter your equation sign: '))
num=float(input('enter first number: '))
num_2=float(input('enter second number: '))

if selection==1:
    print(num-num_2)

if selection==2:
    print(num+num_2)

if selection==3:
    print(num*num_2)

if selection==4:
    print(num/num_2)


