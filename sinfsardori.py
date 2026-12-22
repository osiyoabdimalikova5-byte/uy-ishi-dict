ovozlar=["Ali", "Vali", "Ali", "Aziza", "Ali"]
natija={}

for ism in ovozlar:
    if ism in natija:
        natija[ism]+=1
    else:
        natija[ism]=1

golib=""
eng_kop =0

for ism, ovoz in natija.items():
    if ovoz>eng_kop:
        eng_kop=ovoz
        golib=ism

print(golib, "(", eng_kop, "ovoz )")