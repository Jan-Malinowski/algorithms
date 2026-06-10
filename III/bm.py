NO_OF_CHARS = 26
def bayer_moore(s, key):
    shift = [len(key)]*NO_OF_CHARS

    for i in range(len(key)):
        shift[ord(key[i])-ord("A")]=len(key)-i-1

    if(len(key)>len(s)):
        return [0]
    
    ans = []
    m=len(key)
    n=len(s)
    i = m-1
    j = m-1

    while i < n:
        start_i=i
        while j>=0 and i<n:
            if s[i]==key[j]:
                i-=1
                j-=1
            else:
                x = shift[ord(s[i])-ord("A")] - (m-1-j)

                if m-j > x:
                    i=start_i+1
                else:
                    i=start_i+x

                if i>=n:
                    return ans
                
                j=m-1
                break
        if j<0:
            ans.append(i+1)
            i=start_i+1
            j=m-1

    return ans


print(bayer_moore("ABGHHAABGBDEABGBD", "ABGBD"))
