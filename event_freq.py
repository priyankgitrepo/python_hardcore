def event_freq(input:list)->list:
    freq = {}
    for users in input:
        freq[users] = freq.get(users,0) + 1
        #freq = append.freq[users]
        #print(freq)
    out = []
    for key,value in freq.items():
        if value >=10:
            #print(key,value)
            #out.append(key,value)
            print(freq.items())
    return out

    #return freq

print(event_freq([
    "user1", "user2", "user1",
    "user3", "user2", "user1",
    "user4", "user2", "user3",
    "user1", "user1", "user1",
    "user1", "user1", "user1",
    "user1", "user1", "user1",
    "user1", "user1", "user1",

]))
 