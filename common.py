def common_ele(num1:list,num2:list) -> list:
    num = list(set(num1) & set(num2))
    return num

def common_ele_for(num1:list,num2:list) -> list:
    num = []
    for i in range(0,len(num1),1):
        #print(num1[i])
        for j in range(0,len(num2),1):
            if num1[i] == num2[j]:
                num.append(num1[i])

    return num


def common_ele_for1(num1:list,num2:list) -> list:
    num = []
    for i in num1:
        #print(num1[i])
        if i in num2:
            num.append(i)

    return num

print(common_ele_for1([10, 20, 30, 40, 50],[20, 40, 60, 80, 50, 90, 100, 23]))
