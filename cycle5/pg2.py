import datetime as d 
import time 
now=d.datetime.now() 
print("Current time and date:",now) 
print("Current year:",now.year) 
print("Month of the year:",now.month) 
print("Week number of the year:",now.strftime("%U")) 
print("Week day of the week:",now.strftime("%A")) 
print("Day of the year:",now.strftime("%j")) 
print("Day of the month:",now.day) 
print("Day of the week:",now.strftime("%W"))