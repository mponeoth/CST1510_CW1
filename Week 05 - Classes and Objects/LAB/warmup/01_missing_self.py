# BROKEN ON PURPOSE.
# Run it, read the last line, then fix it.


class Record:
   def __init__(self,percent): 
            self.percent=percent
   def status(self):    # this parameter should be self
         return self.percent
     
r1 = Record(95)
print(r1.status())



class Kayit:
   def __init__(self): 
        pass
   def status(self,percent):    # this parameter should be self
         return percent
     
r2 = Kayit()
print(r2.status(95))
