def freq_in_sent(sent: str) -> dict:
    input = list(sent)
    #input = sent.split('')

    freq = {}
    for inp in input:
        freq[inp] = freq.get(inp,0) + 1
    #freq_sorted = sorted(freq.items(),key = lambda x:x[1],reverse = True)    
    freq_filter = dict(filter(lambda x:x[1] % 2 == 0,freq.items()  ))
    return freq_filter


print(freq_in_sent("Here is the key to success,Here is the key to success"))  