def sum_of_two(num:list,target:int) -> dict:
    out={}
    out [target] = []
    for i in range(0,len(num),1):
        for j in range(i+1,len(num),1):
            if num[i] + num[j] == target:
                #out["target"]
                out[target].append([num[i],num[j]])
                #out[target].append(num[j])
            else: -1    
    return out            




    #return num

print(sum_of_two([2,4,5,7,11,15],-9))
