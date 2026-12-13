def replace_num(input: str) -> str:
    s = input
    a = list(s)
    print(a)
    
    for i in range(0,len(input),1):
        print("index is ",i, "Character is ",a[i],ord(a[i]))
        #print(a[i])


replace_num("p1r1e1")