l1=(1,2,3)
l2=(4,5,6)
l3= list(map(lambda t,a: t+a,l1,l2))
print(l3)


def square(n):
    return n*n
    
l4=[1,2,3,4,5]
l5= list(map(square,l4))
print(l5)
