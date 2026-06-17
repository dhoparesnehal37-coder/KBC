try:
   username = input("enter username:")
   if username != "admin":
      raise exception("user not found")
   print("login successful")

except Exception as e:
   print("error:", e)``
finally:
   print("login process completed") 