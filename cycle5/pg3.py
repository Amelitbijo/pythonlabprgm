from datetime import date,timedelta 
today=date.today() 
yesterday=today-timedelta(days=1) 
tommarow=today+timedelta(days=1) 
print("Yesterday:",yesterday) 
print("Tomarrow:",tommarow) 
print("Today:",today)