# write in a file

with open('c3.txt', 'a') as file:
    file.write('Hello, this is c2 file!')
    file.write('\nThis is the second line')
    file.write('\nTHis is the tird line')
    print('Content written 2 c2.txt')