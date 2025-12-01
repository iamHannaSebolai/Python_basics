import datetime
#from datetime import datetime


today = datetime.date.today()
#print(today)

month = datetime.date.today().month
#print(month)

now = datetime.datetime.now()

current_time = now.strftime("%H:%M:%S")
#print(current_time)




#==========
# math modules
#=========
import math 

#print(math.sqrt(90))

import camelcase

c = camelcase.CamelCase()

text = "Hello world"
print(c.hump(text))