# num1 = 5
# num2 = 9
# def func(num4, num5):
#     return(num4 + num5)
# func(num1, num2)
# func(16, 8)
# func(7, 13)
# result=func(8, 9)
# print(result)
# number=input("Give me a number")
# def func(number):
#     return(number * number * number)
# result=func(int(number))
# print(result)
# number2=input("Give me a second number")
# number3=input("Give me a third number")
# result=func(int(number2)) + func(int(number3))
# print(result)
def func(number1, number2=10):
    return(number1 + number2)
print(func(17, 20))
def func(num=5):
	return num * 2
print(func(2))
print(func(10))
print(func())
tst1 = 'abc'
tst2 = 'def'
def func1(txt):
	return txt.upper()
def func2(txt1, txt2):
    pass
res = func2(func1(tst1), tst2)
print(res)
# Имена функций должны быть глаголами.
# Имя каждой функции должно точно отражать то, что функция делает.
# Функция должна делать только то, что явно подразумевается её названием, и не делать другого.
# Каждая функция должна выполнять только одно действие.
# Используйте внутри функций вспомогательные функции.
# Код функций лучше не делать длиннее 10-15 строк.
# Длинные функции лучше разбивать на ряд вспомогательных.
# Используйте общепринятые префиксы в именах функций: show, get, set, calc, create, change, check.
# Если имя функции состоит из двух и более слов, то следует их отделять друг от друга нижним подчеркиванием _, например, get_sum.
# Выносите дублирующийся код в функции.
def get_student_info(firstname, secondname, coursenumber):
    print(firstname.capitalize())
    print(secondname.upper())
    print(coursenumber)
get_student_info("nikita", "makarov", 7183832)
def calc_area_of_rectangle(side1, side2):
    print(side1 * side2)
calc_area_of_rectangle(17, 299)
def calc_bigger_number(number1, number2):
    if number1 - number2 < 0:
        print(str(number2) + " is bigger")
    else:
        print(str(number1) + " is bigger")
calc_bigger_number(18, 22)
def check_type_of_variable(variable):
    if type(variable) is not str:
        return str(variable)
print(check_type_of_variable([1, 2, 3, 4, 5]))
def even_numbers_list(number):
    lst = []
    i=0
    while i <= number:
        if i %2 == 0:
            lst.append(i)
        i += 1
    return lst
print(even_numbers_list(11))
def number_to_weekday(number):
    lst = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
    if number < 0 or number > len(lst):
        return "Out of range"
    return lst[number - 1]
print(number_to_weekday(7))