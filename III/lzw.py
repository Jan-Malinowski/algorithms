def lzw_compression(text):
    dict_size = 26
    dictionary = {chr(i): i-65 for i in range(65, 91)}

    curr_str = ""
    compressed = []

    for symbol in text:
        string_plus_symbol = curr_str + symbol
        if string_plus_symbol in dictionary:
            curr_str=string_plus_symbol
        else:
            compressed.append(dictionary[curr_str])
            dictionary[string_plus_symbol]=dict_size
            dict_size+=1
            curr_str=symbol

    if curr_str:
        compressed.append(dictionary[curr_str])

    return compressed


def lzw_decompression(compressed):
    dict_size = 26
    dictionary = {i-65: chr(i) for i in range(65, 91)}

    curr = dictionary[compressed[0]]
    ans = curr
    prev = curr
    dict_size=26

    for num in compressed[1:]:
        if num in dictionary:
            curr = dictionary[num]
        else:
            curr=prev+prev[0]
        ans+=curr
        dictionary[dict_size]=prev+curr[0]
        dict_size+=1
        prev=curr

    return ans


oryginalny_tekst = "ABABCBABABAACPTAAAAAAABABAAAAA"
print(lzw_compression(oryginalny_tekst))
print(lzw_decompression(lzw_compression(oryginalny_tekst)))
print(oryginalny_tekst)