'''print("Hello world")
string="Hello world"
print(string)
# {}[]()<>
number=15
count_of_comics=20
number1=10.105
# snake case, written using _, used in Python for naming variebles
# camel case, countOfComics
# Pascal case, CountOfComics, used in python for naming class
# Kebab case, count-of-comics, used in Python for naming folders and files
# Data types=primitives(string, number, float, boolean), link(list, dict, set, tuple), None, bytes, range
count_of_comics=input("How many comics?")
print(count_of_comics)
print(count_of_comics+"6"+" comics")# concat, we cane concatinate a lot of strings
print(int(count_of_comics)+6)# int makes from string or float number
print(int(10.06)+6)
print(str(10.06)+str(6))# str makes from float or number string
print(float(count_of_comics)+6)# float makes from string float(number with .00)
number2=30/2
print(number2)
number3=number2**3
print(number3)
res = 2 + 3 * 4
print(res)
res = 10 - 6 * 3 - 5
print(res)
print(11%3)
txt1 = '12'
txt2 = '+'
txt3 = '5'
txt4 = '17'
print(txt1+txt2+txt3+txt4)
print(4 * "a1b2")
typeOfShoes="red cool shoes"
lastOne=(len(typeOfShoes))
print(typeOfShoes[0])
print(typeOfShoes[-1])
print(typeOfShoes[lastOne - 1])
cite="he said:\"wow\""
print(''
Hi my name is Nikita
'')
# boolean True or False and None
if 1>0:
    print(10)
else:
    print(20)
age=input("How old are you?")
if int(age)>18:
    print("Ye you can drive")
else:
    print("You cant drive yet ")"
age=input("How old are you?") # 
vechile=input("What kind of vechile do you want") # a-16, b,c-18
if int(age)>16 and vechile=="a":
    print("Ye you can drive bike")
elif int(age)>18 and(vechile=="b" or vechile=="c"):
    print("You can drive a car")
else:
    print("You cant drive yet")'''
# False values, values that are not true, None, 0.0, 0, "", empty list[], range(), dictionary{}, set(), when it comes in if it will always be False.
if not None: 
    print("ok")
else:
    print("not ok")
# Logical expressions, and, or, not(opposite)
tst1 = 5
tst2 = -5
if tst1 > 0 and tst1 < 7 or tst2 < -10:
    print('+++')
else:
    print('---')
tst1 = 1
tst2 = 10
if tst1 < 5 or tst2 > 9 and tst2 < 15:
    print('+++')
else:
    print('---')
# Пусть в переменной month хранится порядковый номер месяца.
#  Он должен быть в интервале от 1 до 12. В противном случае пусть выводится сообщение об ошибке. 
#  Далее для каждого корректного номера месяца пропишите сообщение о том, к какой поре года он относится.
selected_month=int(input('What is your favorite month?'))
if selected_month>0 and selected_month<13:
    match selected_month:
        case 3 | 4 | 5:
            print('Spring!!!')
        case 6 | 7 | 8:
            print('Summer!!!')
        case 9 | 10 | 11:
            print('Fall!!!')
        case _: 
            print('Winter!!!')
else:
    print('That month does not exist')
# selected_month=int(input('What is your favorite month?'))
# if selected_month>0 and selected_month<13:
#     if 2<selected_month<6:
#         print('Spring!!!!')
#     elif 5<selected_month<9:
#         print('Summer!!!!')
#     elif 8<selected_month<11:
#         print('Fall!!!!')
#     else:
#         print('Winter!!!!')
# else:
#     print('That month does not exist')
tst=12345
res=0
for element in str(tst):
    # res=int(element)+res
    res=element+str(res)
print(res)
tst = (1, 2, 3, 4, 5, 6, 7)
for element in tst:
    if element%2==0:
        print(element)
tst = {1, 3, 6, 7, -9, 12, -15}
for element in tst:
    if element<0:
        print(element)
        break
