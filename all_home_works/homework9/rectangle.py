def rectangle_a(a,b):
    for _ in range(a):
        print("*", end="")
    print()

    for _ in range(b):
        print("*", " " * (a-4) , "*")  # A
    
    for _ in range(a):
        print("*", end="")
    print()

rectangle_a(5,6)

def rectangle_b(a,b):
    print("*" * a)

    for _ in range(b):
        print("*", " " * (a-4) , "*")  # B
    
    print("*" * a)

rectangle_b(6,5)


