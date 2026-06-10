def prepare(key):
    nexts=[0]*len(key)
    len_ = 0
    m = len(key)
    nexts[0] = 0

    i = 1
    while i < m:
        if key[i] == key[len_]:
            len_ += 1
            nexts[i] = len_
            i += 1
        else:
            if len_ != 0:
                len_ = nexts[len_ - 1]
            else:
                nexts[i] = 0
                i += 1
    return nexts

def kmp(s, key):
    nexts=prepare(key)
    i = 0
    j = 0
    res = []

    while i < len(s):
        if s[i] == key[j]:
            i += 1
            j += 1
            if j == len(key):
                res.append(i - j)
                j = nexts[j - 1]
        else:
            if j != 0:
                j = nexts[j - 1]
            else:
                i += 1
    return res 



print(kmp("abcbbabccabbabc", "abc"))