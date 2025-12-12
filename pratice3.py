p1="make a lotof money"
p2="buy this"
p3="click this"
p4="make more money"

message=int(input("enter the mesage"))

if p1 in message or p2 in message or p3 in message or p4 in message:
    print("it is a spam")
else:
    print("it is not a spam")