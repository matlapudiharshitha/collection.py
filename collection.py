#collections.python 
#list of collection 
list_name = ['apple', 'banana', 'cherry'] #syntax
flowers = ['rose', 'lilly', 'tulip']
print(flowers)
#important properties of list 
#list lo values ye oder lo add chesthamo ade oder lo unthai 
#ordered 
a = [10,20,30,40,50,60,70,80,90]
print(a)
#allow duplicate values 
#same value can store multiple times 
a = [10,20,10,40,30,40,50,60,50,70,60]
print(a)
#mutalble means in an existing list we can change values 
a = [10,20,40,50,60]
a[4] = 100
print(a)
#Adding methods in list 
#adding means already existing list lo new element add cheyathaniki use chestham 
#1.append()
#append()method is used to add single element at the end of the list 
#list_name.append(value)
numbers = [10, 20, 30,40]
numbers.append(56)
print(numbers)
numbers.append(40)
print(numbers)
flowers =["rose", "lilly", "tulip"]
flowers.append("sunflower")
print(flowers)
#extend()
#extend()method is used to add multiple elements from another collection to the existing list
#oka list lo multiple values in inko list loki add cheyali anthe extend()use chestham 
#syntax list1.extend(list2)
a = [10, 20, 30, 40, 50]
b = [60, 70, 80,90, 100]
a.extend(b)
print(a)
b.extend(a)
print(b)
a = [20, 40]
a.append([30, 50])
print(a)
b = [60, 70]
b.extend([80, 90])
print(b)
#insert()
#manki kavalisna place lo new value add cheyali anthe insert() use chestham 
#. index = postion 
#. value = add cheyalisna element 
a = [10,30,30,40,50,60]
a.insert(5, 20)
print(a)
#Removing methods in list 
#1.remove()
#2.pop()
#3.clear()

#.remove()
#the remove method is used to remove a specifc value from the list 
a = [100,200,300,400,500]
a.remove(500)
print(a)
fruits = ["apple", "banana","mango", "custurd"]
fruits.remove("custurd")
print(fruits)
#pop()
#particular position lo unna value in remove cheyali anthe pop() use chesthm 
a = [10,300,4000,500,29,20]
a.pop(4)
print(a)
#clear()
#list lo vunna elemets anni remove cheyali anthe clear() use chestham 
a = [40,50,60,70,80,90]
a.clear()
print(a)
a = [10, 20, 30]
a.insert(1, 100)
print(a)
x =[34, 45, 56,45, 34, 79]
x.count(45)
print(x)


#extra methods of python 
#count ()
#list.count(element)
x = [10, 20,30,20,40,20]
print(x.count(20))

#sort()method
#list elements ni ascending order lo arange chestundi 
# small to big 
a = [50, 60, 70, 20 ,40] 
a.sort()
print(a)
#sort(reverse true)
#descending order big to small 
a =[20,30,40,70,100,103,140]
a.sort(reverse=True)
print(a)
#+ operator(adding one list to another)
#two list ni comabain cheythaniki +operator use chestharu
a =[10,40,50,60,20,40]
b =[94,60,39,20,60,48]
c = a + b
print(c)
a = ["apple", "banana", "mango"]
b = ["keera", "tomota", "orange"]
c = a + b
print(c)
#copy()Method
#existing list lo unna elementsni another list loki copy cheyathaniki use chesthm 
a = [10, 30, 40, 60,56]
b = a.copy()
print(a)
print(b)
#len() function list length 
a = [10, 30,50,60,20,56,38,50,]
print(len(a))