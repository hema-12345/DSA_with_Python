n=int(input("enter the stack length : "))
stack=[]
while True:
    print("Enter the operation no :\n 1.push \n 2.pop \n 3.peak \n 4.exit \n 5.")
    op=int(input())
    if op==1:
        if len(stack)==n:
            print("STACK OVERFLOW OCCURED")
        else:
            val=int(input("enter element to add into stack :"))
            stack.append(val)
            print(val ,"added successfully")
            print(stack)
    elif op==2:
        if len(stack)==0:
            print("stack underflow occured")
        else:
            stack.pop()
            print(stack)
    elif op==3:
        if len(stack)==0:
            print("stack is empty")
        else:
            print(f"peak element{stack[-1]}")
    elif op==4:
        print("while loop exiting....")
        break
    
        

