try:
    n1=int(input("Enter a first number:"))
    n2=int(input("Enter a first number:"))
    div=n1/n2

except ZeroDivisionError as e:
    print(e)
except ValueError as e:
    print(e)
except :
    print("An unexspected error occured:")
else:
    print("Division of",n1,"and",n2,"is:",div)
finally:
    print("Excution completed")