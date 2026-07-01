# # # value=(1, 2, 3, [1, 2, 3], [4, 5, 6])
# # # tpl=tuple("abcde")
# # # print(tpl)
# # # tuple1=(1,)
# # # lst=value[-1]
# # # print(lst)
# # # # value[0]=10
# # # # can not chnage a cortege/tupil
# # # print(len(tuple1))
# # # tpl1 = ('1', '2', '3')
# # # tpl2 = ('4', '5', '6')
# # # tpl3 = ('7', '8', '9')
# # # res = tpl1 + tpl2 + tpl3
# # # print(res)
# # # tpl1 = (3, 4)
# # # tpl2 = (1, 2)
# # # tpl3=tpl2 + tpl1
# # # print(tpl3)
# # # res = tpl2 * 3
# # # print(res)
# # # tpl1 = ('1', '2', '3')
# # # tpl2= tpl1 * 3
# # # print(tpl2)
# # # tpl1 = ('a', 'b')
# # # tpl2 = (1, 2)
# # # tpl3 = tpl1 + tpl1 + tpl2
# # # print(tpl3)
# # tpl = (2, 4, "6", 10)
# # res=2 in tpl
# # i=0
# # while i < len(tpl):
# #     print(i)
# #     if tpl[i] == 8:
# #         print("Contains 8")
# #         break
# #     else:
# #         i += 1
# # print(res)
# # res1="6" not in tpl
# # print(res1)
# # tpl = ('abc', 'def')
# # res='d' in tpl
# # print(res)
# # tpl = ('1', '2', '3')
# # res = '1' not in tpl
# # print(res)
# # tpl1 = ('ac', '3', 4, 'bd', 5)
# # tpl2 = (1, 2, 3)
# # res1 = 4 in tpl1
# # res2 = 2 not in tpl2
# # print(res1)
# # print(res2)
# tpl = ("a", "b", "c") # ("a", "d", "e", "f")
# string1, string2, string3=tpl
# print(string1)
# print(string2)
# print(string3)
# lst=list(tpl)
# lst.remove("b")
# lst.remove("c")
# lst.append("d")
# lst.append("e")
# lst.append("f")
# tpl=tuple(lst)
# print(tpl)
# tpl1 = ('1', '2', '3')
# tpl2 = ('4', '5')
# lst1=list(tpl1)
# lst2=list(tpl2)
# lst1.extend(lst2)
# tpl1=tuple(lst1)
# print(tpl1)
tpl = ('1', '2', '3', '4', '5')
string="-".join(tpl)
print(string)
tpl = ('1', '2', '3', '4', '5')
string="".join(tpl)
print(string)
def create_tupil_from_string(string):
    return tuple(string)
print(create_tupil_from_string("abcde")) # ("a", "b", "c", "d", "e")
