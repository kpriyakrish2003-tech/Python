#task 1

a=int(input("Enter a number 1:"))
b=int(input("Enter a number 2:"))
c=int(input("Enter a number 3:"))

if a>=b and a>=c:
    print(a)
elif b>=a and b>=c:
    print(b)
else:
    print(c)


#task 2

a=int(input("Enter a number 1:"))
b=int(input("Enter a number 2:"))
c=int(input("Enter a number 3:"))

if a<=b and a<=c:
    print(a)
elif b<=a and b<=c:
    print(b)
else:
    print(c)


#task 3
    
num=int(input("Enter a number:"))

if num>0:
    print("Positive")
elif num<0:
    print("Negative")
else:
    print("Zero")


#task 4

days=int(input("Enter number of days late:"))

if days<=5:
    print("40 paisa per day")
elif days>=6 and days<=10:
    print("65 paisa per day")
else:
    print("80 paisa per day")


#task 5

a=int(input("Enter first number:"))
b=int(input("Enter second number:"))
opt=input("Enter operator (+,-,*,/):")

if opt == '+':
    print(a+b)
    
elif opt == '-':
    print(a-b)
    
elif opt == '*': 
    print(a*b)
    
elif opt == '/':
    print(a/b)
    
else:
    print("Invalid operator")


#task 6

num=int(input("Enter a number:"))

if num%5 == 0 and num%3 == 0 and num%7 == 0:
    print("Multiple of 5, 3 and 7")

elif num%5 == 0:
    print("Multiple of 5")

elif num%3 == 0:
    print("Multiple of 3")

elif num%7 == 0:
    print("Multiple of 7")

else:
    print("Not a multiple of 5, 3 or 7")


#task 7

weight = float(input("Weight of the parcel:"))
booking = input("Enter 'O' for ordinary and 'E' for express:")

if booking == 'O':
    if weight <= 100:
        print("Ordinary booking Rs.80")
    elif weight <=500:
        print("Ordinary booking Rs.150")
    elif weight <=1000:
        print("Ordinary booking Rs.210")
    else:
        print("Ordinary booking Rs.250")

elif booking == 'E':
    if weight <= 100:
        print("Express booking Rs.100")
    elif weight <=500:
        print("Express booking Rs.200")
    elif weight <=1000:
        print("Express booking Rs.250")
    else:
        print("Express booking Rs.300")

else:
    print("Invalid booking")


#task 8

price=int(input("Price of laptop:"))
if price <=50000:
    discount=0
elif price <=100000:
    discount=price*10//100
elif price <=150000:
    discount=price*15//100
else:
    discount=price*20//100

total_price =price-discount

print("Price of laptop:",price)
print("Discount:",discount)
print("Total price:",total_price)


