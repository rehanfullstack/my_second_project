tup = (1,(1,2,3),[100,200,300])

for t in tup:
    print(t)

# if tuple contains  list than that list is mutable
# but tuple is still immutable

tup[2][2] = 1000

print(tup)