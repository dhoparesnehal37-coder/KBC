try:
    num=int(input())
    print(10/num)
    #ecept exception as e:
    #statements
    

    # except exception as e:
    #    statement

except ValueError:
    print("error occured: you have to enter valid number" )

except ZeroDivisionError:
       print("cant divide by zero")

       print("we handled the error")
    