def find_index(n):
    index=n.find('is')
    while index!=-1:
        print(index)
        index=n.find('is',index+1)
    print('end')
n=input('enter any str : ')
find_index(n)
