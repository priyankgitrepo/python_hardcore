#filter
#sort
#lambda

#find the number of users whose count is greater than 2 they are even and sorted from high to low
#lambda arguments: value_if_true if condition else value_if_false

def fil_sor_lam (users:list) -> dict:
    output = {}
    for u in users:
        output[u] = output.get(u,0) + 1
    
    #return sorted(output.items(),key = lambda x:x[1],reverse=True)[:2]
    output = dict(filter(lambda x: x[1] % 2 == 0 , output.items()  ))
    return sorted(output.items(),key = lambda x:(x[1],x[0]),reverse = False)

print(fil_sor_lam([
    "user21", "user212", "user1",
    "user3", "user2", "user1",
    "user4", "user2", "user3",
    "user1", "user1", "user1",
    "user1", "user1", "user1",
    "user1", "user1", "user1",
    "user1", "user1", "user1",

]))
 