def printnumber(n):
  literation = 0
  print("the total number entered my user is",n)
  literation+=1
  print("total literation done by computer is",literation,"\n")
printnumber(10)
printnumber(200)
print("\n with any 'n' the time taken by the computer will not change")

def OnTime(n):
  iteration=0
  for i in range(1,n+1):
    iteration+=1
  print("When n is ",n," Iterations = ",iteration)

OnTime(10)
OnTime(20)
OnTime(42)

print("\nWith every 'n' the time taken and iterations will increase linearly")

def test(n):
  iteration = 0
  for i in range(0,n):
    for j in range(0,n):
      print("*",end="")
      iteration+=1
    print("")
  print("\nwhen n is",n,"iteration =",iteration)
test(5)
test(4)
test(3)

print("\n with every 'n' the taken = n^2")
print("(n^2)")

number = int(input("Input number:"))
result = 0
temp = number
while temp!=0:
  digit = temp % 10 
  result = result+digit**3
  temp = temp//10
print(result)
if number == result:
  print(number, "is an armstrong number ")
else:
  print(number, "is not an armstrong number ")

number = int(input("Input number:"))
s = 0
temp = number

while temp!=0:
  digit = temp%10
  s = s+digit**3
  temp = temp//10
if number == s:
  print(number, "is an armstrong number ")
else:
  print(number, "is not an armstrong number ")


def roman_to_int(a):
  roman={'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':1000}
  int_form=0
  for i in range(len(a)):
    if i+1<len(a) and roman[a[i]]<roman[a[i+1]]:
      int_form-=roman[a[i]]
    else:
      int_form+=roman[a[i]]
  return int_form

a=input("enter a roman numeral")
print("interger form of",a,"is",roman_to_int(a))

# Program to check if the given number is a palindrome 


# Take input from the user
number = int(input("Enter your Number : "))


# Store the number for comparision later 
store  = number
reverse=int(0)


# while number is not 0 all last digit to reverse number
while(number>0):
  rem = (number%10)
  reverse = reverse*10 + rem
  number//=10


# Print reversed number
print("\nReversed number : ",reverse)


# Check if palindrome or not
if(store==reverse):
  print("\nPalindrome")
else:
  print("\nNot palindrome")

numberLargest = int(input("Enter the largest number: "))
numberSmallest = int(input("Enter the smallest number: "))
while numberSmallest:
    numberStore = numberSmallest
    numberSmallest = numberLargest % numberSmallest
    numberLargest = numberStore

print("HCF is: ", numberLargest)

from math import sqrt
number=int(input("Enter your number \n"))
if number>1:
  for i in range(2,int(sqrt(number))+1):
    if(number%i==0):
      print(number, " is not prime")
      break
  else:    
    print(number, " is prime")
else:
  print(number, "is not prime")

def primeSeive(n):
    prime = [True for i in range(n + 1)]
    currentNumber = 2
    while (currentNumber * currentNumber <= n):
        if (prime[currentNumber] == True):
            for i in range(currentNumber ** 2, n + 1, currentNumber):
                prime[i] = False
        currentNumber += 1
    prime[0]= False
    prime[1]= False
    for p in range(n + 1):
        if prime[p]:
            print(p)


n = int(input("Enter number to find all prime numbers less than the number : "))
primeSeive(n)
print ("Following are the prime numbers smaller.")
print ("than or equal to")


