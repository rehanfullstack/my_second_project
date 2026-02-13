f= open('r2.txt','w')
f.write("Hello, this is a sample text")

# reaad
f=open("r2.txt",'r')
txt=f.read()
print(txt)

f.close()

print(type(txt))
count=0
for char in txt:
    if char in 'aeiouAeiou':
        count+=1
print("Number of vowels is in the fie:",count)