 import csv 
d = [] 
n = int(input("Enter the number of records:")) 
for i in range(n): 
csv.reader(file) 
97 
name = input("Enter Name:") 
age = int(input("Enter Age:")) 
city = input("Enter City:") 
d.append({'Name': name, 'Age': age, 'City': city}) 
f = open("student.csv", "w", newline="") 
writer = csv.DictWriter(f, fieldnames=['Name', 'Age', 'City']) 
writer.writeheader() 
writer.writerows(d) 
f.close() 
f = open("student.csv", "r") 
reader = csv.reader(f) 
print('\n') 
for row in reader: 
print(row) 
f.close()