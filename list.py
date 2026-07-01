# lst = [1, 2, 3, 4, 5, True, "Hello world", 10.15, None, [1, 2, 3]]
# print(lst[-1])
# elm=lst[1]
# print(elm)
# lst1=list("12345True10.15None")
# print(lst1)
# #lst2=list(1234) porblem
# string="1-2-3-4-5"
# lst=string.split("-")
# print(lst)
# print(string.split("2"))
# txt = 'a,b,c,d,e'
# print(txt.split(',')) # ['a', 'b', 'c', 'd', 'e']
# txt = 'a_bc_de'
# print(txt.split('_')) # ['a', 'bc', 'de']
# txt = 'ab 12 cd'
# print(txt.split(' ')) # ['ab', '12', 'cd']
# lst = [2, 4, 6, 8]
# res = lst[3] - lst[0]
# print(res) # 6
# lst=[1, 2, 3, 4, 5]
# print(len(lst))
# tst = '12abc45'
# string=tst
# print(len(string))
# lst=[1, 2, 3, 4, 5]
# lst[3]=10
# print(lst)
# lst1 = [1, 2, 3]
# lst2 = ['a', 'b', 'c']
# lst1[-1]=lst2[-1]
# print(lst1)
# lst2 = ['a', 'b', 'c']
# lst2.append("d")
# print(lst2)
# lst = []
# lst.append("a")
# lst.append("b")
# lst.append("c")
# print(lst)
# lst = []
# string="abcde"
# for elm in string:
#     lst.append(elm)
#     print(lst)
# lst2 = ['a', 'b', 'c']
# lst2.insert(0, 2)
# print(lst2)
# lst = [3, 6, 12]
# lst.insert(2, 9)
# print(lst)
# lst1=[1, 2, 3, 4]
# lst2=[5, 6, 7, 8]
# lst1.extend(lst2) # combines lists
# print(lst1)
# lst1 = ['a', 'b', 'c']
# lst2 = ['d', 'e']
# lst3 = [1, 2, 3]
# # lst1.extend(lst3)
# # lst2.extend(lst1)
# print(lst2)
# res=lst1 + lst2
# print(res)
# lst1 = ['4', '5', '6']
# lst2 = ['1', '2', '3']
# res=lst2 + lst1
# print(res)
# del lst1[-1]
# print(lst1)
# lst2.remove("2")
# print(lst2)
# lst = ['a', 'b', 'c', 'd', 'e']
# lst.remove("b")
# print(lst)
# lst = ['b', 1, 2, 'b', 'c', 2] # result has to have [1, b, c, 2]
# i=0
# while len(lst)>i:
#     if lst[i] in lst[i+1:]:
#         lst.remove(lst[i])
#     else:
#         i += 1
# print(lst)
lst=[1, 2, 3, 4, 5]
print(lst.remove(5),111)
print(lst.pop(2),222)
print(lst)
lst = ['a', 'b', 'c', 'd', 'e']
string = lst.pop(1)
print(string)
lst.clear()
print(lst)
lst1 = [1, 2, 3]
lst2 = [4, 5, 6]
res = lst1 + lst2
print(res)
lst2.clear()
print(lst2)