matn=input("Matnni kiriting: ")
unli="aeiouAEIOU"
sum=0
for i in matn:
    if i in unli:
        sum=sum+1
print(sum)