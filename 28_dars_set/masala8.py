emails = ["a@gmail.com", "b@gmail.com", "a@gmail.com", "c@gmail.com"]

new=[]
for i in emails:
    new.append(i)
    
new=set(new)
print(new)