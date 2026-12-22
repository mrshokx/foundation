phones = ["+998901112233", "+998901112233", "+998909998877",
        "+998909998877", "+998901231212"
        ]
new=[]

for i in phones:
    if phones.count(i)>1:
        new.append(i)

new=set(new)
print(new)