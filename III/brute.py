def finder(s, key):
    ans=[]
    for i in range(len(s)-len(key)+1):
        for j in range(len(key)):
            if s[i+j]!=s[j]:
                break
            if j==len(key)-1:
                ans.append(i)

    return ans

print(finder("abcbbabccabbabc", "abc"))