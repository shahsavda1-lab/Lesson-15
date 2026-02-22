def add(p,q):
    return p+q
def subtract(p,q):
    return p-q
def multiplying(p,q):
    return p*q
def divide(p,q):
    return p/q

print('Please select the operation: ')
print('a. Add')
print('b. subtract')
print('c. multiply')
print('d. divide')

h=input('Enter your choice(a/b/c/d): ')
num_1=int(input('Please enter the first number: '))
num_2=int(input('Please enter the second number: '))

if h=='a':
    print(num_1,'+',num_2,'=',add(num_1,num_2))
elif h=='b':
    print(num_1,'-',num_2,'=',subtract(num_1,num_2))
elif h=='c':
    print(num_1,'*',num_2,'=',multiplying(num_1,num_2))
elif h=='d':
    print(num_1,'/',num_2,'=',divide(num_1,num_2))
else:
    print('This is an invalid input, please try again')