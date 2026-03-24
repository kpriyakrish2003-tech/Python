#task 1

n=int(input("Enter a number:"))
for i in range(1,11,1):
    if n%1==0:
        print(i)

#task 2

n=int(input("Enter a number:"))
for i in range(1,n+1):
        print(2*i,end=" ")

#task 3

n=int(input("Enter a number:"))
for i in range(1,(n*2)+1,2):
        print(i)

#task 4

n=int(input("Enter a number:"))
for i in range(3,(n*3)+1,3):
    print(i)

#task 5

n=int(input("Enter a number:"))
for i in range(5,(n*5)+1,5):
    print(i)

#task 6

n=int(input("Enter a number:"))
for i in range(2,n+1,2):
    print(i)

#task 7

n=int(input("Enter a number:"))
for i in range(1,n+1):
    if i%2==0 or i%3==0:
        print(i)

#task 8

n=int(input("Enter a number:"))
for i in range(1,n+1):
    if i%2==0 or i%5==0 or i%7==0:
        print(i,end=" ")

#task 9

n=int(input("Enter a number:"))
count=0
i=1
while count<n:
    if i%3==0 or i%5==0 or i%7==0:
        print(i,end=" ")
        count+=1
    i+=1

#task 10(sum)

n=int(input("Enter a number:"))
s=0
while n>0:
    m=n%10
    s=s+m
    n//=10
print(s)

#task 11(count)

n=int(input("Enter a number:"))
count=0
while n>0:
    n//=10
    count+=1
print(count)

#task 12

n=int(input("Enter a number:"))
for i in range(1,n+1):
    if n%i==0:
        print(i)

#task 13

n=int(input("Enter a number:"))
c=0
for i in range(1,n+1):
    if n%i==0:
        c+=1
print(c)

#task 14(prime number or not)

n=int(input("Enter a number:"))
count=0
for i in range(2,n,1):
    if n%i==0:
        count+=1
if count==0:
    print("yes")
else:
    print("no")

#task 15

n=int(input("Enter a number:"))
for num in range(2,n+1):
    count=0
    for i in range(1,num+1):
        if num%i==0:
            count+=1
    if count==2:
        print(num,end=" ")

#task 16

n=int(input("Enter first number:"))
m=int(input("Enter second number:"))
gcf=1
for i in range(1,n+1):
    if n%i==0 and m%i==0:
        gcf=i
print(gcf)

#task 17

a=int(input("Enter first number:"))
b=int(input("Enter second number:"))
for i in range(1,a+1):
    if a%i==0 and b%i==0:
        print(i,end=" ")

#task 18(fibonacci series between 0 to 50)
n=50
a=0
b=1
print(a,end=" ")
print(b,end=" ")
for i in range(0,n,1):
    s=a+b
    if s>=n:
        break
    print(s,end=" ")
    a,b=b,s

#task 19

num=int(input("Enter a number:"))
fact=1
for i in range(1,num+1):
    fact=fact*i
print("factorial=",fact)

#task 20

even=0
odd=0
n=int(input("Enter a number:"))
for i in range(1,n+1,1):
    num=int(input("Enter number:"))
    if i%2==0:
        even+=num
    else:
        odd+=num
print("even:",even)
print("odd:",odd)

#task 21

n=int(input("enter a number:"))
o=n
r=0
while n>0:
      d=n%10
      r=(r*10)+d
      n//=10
if o==r:
      print("palindrome")
else:
      print("not a palindrome")

#task 22
      
num = int(input("Enter a number:"))
temp = num
sum = 0
while num > 0:
    digit = num % 10
    sum+= digit ** 3
    num = num // 10

if temp == sum:
    print("Armstrong number")
else:
    print("Not an Armstrong number")

#task 23(patterns)Pattern 1

for i in range(1,6,1):
    for j in range(1,6,1):
        if i==1 or i == 5 or j ==1 or j == 5 :
            print("*",end=" ")
        else:
            print(" ", end=" " )
    print()
    
#Pattern 2        

for i in range (1,6,1):
    for j in range(1,i+1,1):
        print(chr(96+i), end =" ")
    print()
