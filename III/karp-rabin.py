def kr(text, pattern):
    m=len(pattern)
    n=len(text)

    d = 27
    q = 10**9+7

    h = pow(d, m - 1, q)
    p_hash = 0
    t_hash = 0
    result = []

    for i in range(m):
        p_hash = (d*p_hash+(ord(pattern[i])-ord("A")+1)) % q
        t_hash = (d*t_hash+(ord(text[i])-ord("A")+1)) % q

    for i in range(n-m+1):
        if p_hash==t_hash:
            if text[i:i+m] == pattern:
                result.append(i) 
        if i<n-m:
            t_hash=(d*(t_hash-(ord(text[i])-ord("A")+1)*h) + (ord(text[i+m])-ord("A")+1)) % q

    return result


print(kr("ABCBBABCCABBABC", "ABC"))
