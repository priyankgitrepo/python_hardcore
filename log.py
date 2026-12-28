def log_processing(log:str)->dict:
    input = log.split(" ",4)
    keys = ["date", "time", "level", "service", "message"]
    output = {}
    #output["date"] = input[0]
    #output["time"] = input[1]
    #output["level"] = input[2]
    #output["service"] = input[3]
    #output["message"] = input[4]
    for i in range(0,len(keys),1):
        output[keys[i]] = input[i]

    
    return output 

print(log_processing("2026-12-27 10:30:45 ERROR payment_service Payment transaction failed"))