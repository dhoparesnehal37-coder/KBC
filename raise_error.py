class pranavError(Exception):
    pass
age = int(input("enter the age"))
if age<18:
    raise pranavError("not eligible for driving...")