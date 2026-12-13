def counting(s):
    b=[]
    chars=len(s)
    words=len(s.split(' '))
    spaces=s.count(' ')
    tabs=s.count('\t')
    sentences=s.count('.')
    b.append(chars)
    b.append(words)
    b.append(spaces)
    b.append(tabs)
    b.append(sentences)
    v=0
    c=0
    for i in s:
        if i.isalpha():
            if i in 'aeiouAEIOU':
                v+=1
            else:
                c+=1
    b.append(v)
    b.append(c)
    return b
s=input('enter any string : ')
e=counting(s)
d=['Chars','Words','Spaces','Tabs','Sentences','Vowels','Consonants']
for i in range(len(d)):
    print(f'{d[i]}={e[i]}')
    
    
