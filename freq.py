def freq_in_sen(sen:str) -> dict:
    freq_dic = {}
    input_list = sen.split(",")
    for words in input_list:
        freq_dic[words] = freq_dic.get(words,0) + 1



    return freq_dic

print(freq_in_sen("Here is the key to success,Here is the key to success"))    