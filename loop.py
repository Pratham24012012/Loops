#1) table of n : nx1, nx2............nx10
n=int(input("Enter n:"))
for i in range(1,11,1):#i will go from 1 to 10
    print(n, 'x', i, '=', n*i)

#2) summation of n natural numbers
#n=5, 1+2+3+4+5
n=int(input("Enter n: "))
sum=0
for i in range(1,n+1,1):
    sum=sum+i
print(sum)

#3) 1 to 20 at the interval of 3 : 1,4,7,10,13,16,19
for x in range(1,21,3):
    print(x)

#4) 50 to 5 at the interval of 6
#50, 44, 38,......5
#100,95,90,......35
#5, 4,3,2,1,0
for x in range(50,4,-6):
    print(x)

#5) nested loop
for i in range(1,5):# 1 to 4
    for j in range(1,4):#1 to 3
        print('*',end='')
    print()