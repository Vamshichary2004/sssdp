a = 'Hyd is green city. Hyd is hitec city. Hyd is his city'

end = len(a)

while True:
    try:
        index = a.rindex('is', 0, end)
        print(index)
        end = index
    except ValueError:
        break

print('End')
