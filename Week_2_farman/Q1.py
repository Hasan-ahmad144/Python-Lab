# Input from user

num = int(input("Enter an integer: "))

print("Digits in reverse order:")
while num > 0:
    digit = num % 10    
    num=num//10
   
                             # Extract last digit
    print(digit,end=" ")
    


'''n = int(input("Enter number of rows: "))

for i in range(1, n ):          # Outer loop for rows
    for j in range(i):             # Inner loop for letters
        print(chr(97 + j), end=" ")  # 97 is 'a'
    print()                        # New line after each row
'''

'''n=int(input("enter a number"))

for i in range (n,0,-1):
    for j in range (i):
        
        print(j,end=" ")
        
 
    print()
'''
'''
n = int(input("Enter number of rows: "))

for i in range(1, n,-1):           # Start from n, go down to 1
    for j in range(i):              # Print letters from a to current limit
        print(  "*"*1,end=" ")
    print()                         # New line after each row
'''

# Floyd's triangle
'''n = int(input("Enter number of rows: "))
num = 1
for i in range(1, n+1):
    for j in range(i):
        print(num, end=' ')
        num += 1
    print()


'''

# Diamond pattern
'''n = int(input("Enter size (rows for top half): "))
# top half
for i in range(n):
    print(' ' * (n - i - 1) + '* ' * (i + 1))
# bottom half
for i in range(n - 2, -1, -1):
    print(' ' * (n - i - 1) + '* ' * (i + 1))'''

'''
n= int(input("enter a number"))
for  i  in range(n):
    print('  '*(n-i-1) + ' * '*(i+1) )
for i in range (n-2, -1, -1 ):
    print('  '*(n-i-1)+ ' * '*(i+1)   )    
'''
'''n=5  
for i in range (1,n+1):
    print("* "*(n-i+1)+ " "*(i), ) 
for i in range (1,n+1):
    print("* "*(i+1)+ " "*(n-i-1))       '''

'''
n = 5
for i in range(n, 0, -1):
    print(" " * (n - i) + "* " * i)
for i in range(2, n+1):
    print(" " * (n - i) + "* " * i)
'''