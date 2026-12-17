#arithmetic operators 
#addition +
a = 20
b = 10
print(a + b)
#subraction -
a = 30
b = 10
print(a - b)
#multiplication *
a = 45  
b = 5
print(a * b)
#division 
a = 30
b = 19
print(a / b)
#modulus%
a = 55
b = 44
print(a % b)
#exponentiation**
a = 68
b = 30
print(a ** b)
#floor division //
a = 49
b = 56
print(a // b)

#assignment operator 
#equal to =
a = 10
b = 30
print(a)
print(b)
#addition assignment operator +=
a = 40
a += 56
print(a)
#subtraction assignment operation -=
a = 56
a -= 15
print(a)


#comparison or relational operators 
#equal to ==
a = 20
b = 40
print(a == b)
#not equal to !=
a = 56
b = 40
print(a != b)
#greater than > 
a = 20
b = 50
print(a > b)
#less than <
a = 30
b = 40 
print(a < b)
#greater than or equal to >=
a = 40 
b = 50 
print(a >= b) 
#less than or equal to <=
a = 40 
b = 66 
print(a <= b) 


#membership operator 
a = "harshi"
print("a" in a) 
a = "20,30,40,50"
print("60" not in a) 

#string membership operator 
a = "vimu"
print("v" in a)
print("a" in a)


#identity operator 
a = 20 
b = 20
print(a is b)
a = 30 
b = 55
print(a is not b) 
a = 33
b = 40 
print(a is b) #false

a = [20, 40, 60]
b = [30, 40, 60]
print(a is  b)
a = [20, 40, 60]
b = [20, 40, 60]
print(a == b)
print(a is b) 
print(a is not b)
