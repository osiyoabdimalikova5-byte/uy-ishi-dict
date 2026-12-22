matn="assalom"
natija={}

for harf in matn:
    if harf in natija:
        natija[harf]+=1
    else:
        natija[harf]=1

print(natija)