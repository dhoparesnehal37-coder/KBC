class father:
     def display1(self):
          print("this is a parent class")

class mother:
     def display2(self):
          print("this is a parent class")

     pass

class child(father, mother):
     pass
obj=child()
obj.display1()
obj.display2()          