f=open('a3.txt','r')
txt=f.read()
print(txt)


print(type(txt))
count=0
for char in txt:
    if char in 'Ss':
        count+=1
print ("NUmber of s is in the file:",count)