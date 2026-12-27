def freq_in_list(numbers:list) -> dict:
    dic_with_count = {}
    dedup_list = []

    for num in numbers:
        dic_with_count[num] = dic_with_count.get(num,0) + 1     
    #return dic_with_count  

    for key,value in dic_with_count.items():
        #if value == 1:
        if value > 1:  
            dedup_list.append(key)
    return(dedup_list)
  
    

print(freq_in_list([10,50, 20, 10, 30, 20, 10, 50, 80])) 