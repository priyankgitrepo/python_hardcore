def group_cust(input:dict) -> dict:
    output = {}
    for inp in (input):
        print(inp)
        customer_id = inp["customer_id"]
        #print(customer_id[101])
        if customer_id not in output:
            output[customer_id] = []
        output[customer_id].append(inp)    
        
        
        #print("-------------")
        #print(inp["amount"])
        #inp["customer_id"]


    return output
print(group_cust([
    {"customer_id": 101, "amount": 500},
    {"customer_id": 102, "amount": 300},
    {"customer_id": 101, "amount": 200},
    {"customer_id": 103, "amount": 700},
    {"customer_id": 102, "amount": 400},
    {"customer_id": 101, "amount": 100}
]))
