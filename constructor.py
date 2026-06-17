class students:
   
 
     def __init__(self,name):
         self.name= name
    
     print("this is constructor")
     
   
   st = students("jspm")
   st.name = "jspm"
   print("object is created", st.name)