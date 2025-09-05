#(9)
x=1
while x<=1:
    num = int(input("please enter a number:"))
    a=[1,2,3,4,5,6,7,8,9,10]
    temp =1
    for i in a:
        temp = num*i
        print(num,"x",i,"=",temp)
    x+=1

#(10)
for x in range(2):
    n = int(input("Please input a number: "))
    for i in range(1, n + 1):
        for j in range(i):
            print("*", end="")
        print()
    
    print()