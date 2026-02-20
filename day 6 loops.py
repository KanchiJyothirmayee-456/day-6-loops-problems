"""# print 100-1 numbers
num = 100
while num>0:
    print(num)
    num-=1 """

"""# length of a number
n = 4675
count = 0
while n>0:
    n //=10
    count+=1
print(count)"""


"""#sum of the digits:
n = 156
s = 0
while n>0:
    rem = n%10
    n //=10
    s+=rem
print(s)"""

"""#reverse of a number
n=123
rev=0
while n>0:
    rem = n%10
    rev = rev*10+rem
    n //=10
print(rev)"""

"""# palindrome number or not
n=123
temp=n
rev=0
while n>0:
    rem = n%10
    rev = rev*10+rem
    n //=10
print(rev)
print(n)
if temp== rev:
    print("palindrome")
else:
    print("not palindrome")"""

"""#armstrong number
num=153
temp=num
sum=0
while temp>0:
    d=temp%10
    sum+=d**3
    temp //=10
if sum == num:
    print("armstrong number")
else:
    print("not a armstrong number")"""

#perfect number
n=28
s=0
for i in range(1,n):
    if n%i==0:
        s+=i
print(n)
if s==n:
    print("perfect number")
else:
    print("not perfect number")

