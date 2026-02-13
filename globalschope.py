#A variable created inside a function belongs to the local scope of that function and can only be used inside that function


# def myfunc():
#   x = 300
#   print(x)

# myfunc()

def myfunc():
  x = 300
  def myinnerfunc():
    print(x)
  myinnerfunc()

myfunc()

# A varable created in main body of the python code is a global variable and belongs to the global scope.

x = 300

def myfunc():
  print(x)

myfunc()

print(x)