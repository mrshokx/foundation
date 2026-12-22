files = ["data.csv", "report.pdf", "image.jpg", "data2.csv", "summary.pdf"]
new=[]
for i in files:
    new.append(i.split(".")[-1])
    
new=set(new)
print(new)