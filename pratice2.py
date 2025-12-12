marks1=int(input("enter the marks1:"))
marks2=int(input("enter the marks2:"))
marks3=int(input("enter the marks3:"))
total_per=marks1+marks2+marks3/3
if total_per>=40 and marks1>=33 and marks2>=33 and marks3>=33:
    print("you are the pass exam:",total_per)
else:
    print("you are the failed in exam:",total_per)
