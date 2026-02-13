def my_function(title,*args,**kwargs):
    print("Tittle:",title)
    print("Position arguments:",args)
    print("Keyword arguments:",kwargs)

my_function("User Info","emil","Tobias",age=25,city = "Oslo")  