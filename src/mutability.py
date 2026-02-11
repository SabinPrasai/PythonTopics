num = [1, 'two', 3]
def number():
    num.append(4)
    a = num
    return a

def alfa():
    num.append('four')
    b = num
    return b

print ('numeric function:', number())
print('alfa function:', alfa())