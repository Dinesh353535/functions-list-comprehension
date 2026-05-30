#list comperhension----
#every list comperhension can be rewritten as for loop,but every for loop can not be rewritten in list comprehension



#list comperhension
'''a=["codegnan", "python", "course"]
#["CODEGNAN", "PYTHON", "COURSE"]
b=str(a)
print(b.upper())'''

'''for i in a:
    print(i.upper(),end=" ")'''


#syntax
#a=[expr for var in collection/range]

'''a=[i.upper() for i in a]
print(a)'''


'''#task
#i/p:- a=[2,3,4,5,6,8,12,13]
#o/p:- [4,9,16,25,36,64,144,169]

a=[2,3,4,5,6,8,12,13]
b=[(s*s) for s in a]
b=[i**2 for i in a]
b=[pow(i,2) for i in a]
print(b)'''


'''#task
#i/p:- a=["vij", "hyd", "vzg"]
#o/p:- ["Vij", "Hyd", "Vzg"]
a=["vij", "hyd", "vzg"]
b=[i.title() for i in a]
print(b)'''


'''#if-usage in list comprehension
a=[i for i in range(16)]
print(a)'''

'''a=[i*i for i in range(16) if i%2==0]
print(a)'''


'''#task
#i/p:-  fruits=["banana","kiwi","dragon","berry","mango","apple"]
#o/p:- ['banana', 'dragon', 'mango', 'apple']
fruits=["banana","kiwi","dragon","berry","mango","apple"]
b=[a for a in fruits if "a" in a]
print(b)

b=[a for a in fruits if "a" not in a]
print(b)'''

'''#no-elif usage in list comprehension

#if-else usage in list comprehension

a= [i*i if i%2==0 else i*5 for i in range(21)]
print(a)'''


'''#task
#i/p:- a=[1,2,3,4,5]
#i/p:- b=[5,4,3,2,1]
#o/p:- [6,6,6,6,6]

a=[1,2,3,4,5]
b=[5,4,3,2,1]
c=[a[i] + b[i] for i in range(5)]
print(c)

result = [a[i] + b[i] for i in range(len(a))]
print(result)'''


