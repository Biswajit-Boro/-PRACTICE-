x = int(input("Enter a number: "))
y = int(input("Enter a number: "))


total = lambda x,y:x+y
print(total(x,y))


list1 = [1,2,3,4,5]
Lamb = lambda x:x**2
print(list(map(Lamb,list1)))