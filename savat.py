savat={"choy": 2, "somsa": 3}
menyu={"choy": 5000, "somsa": 8000}

jami=0

for nom, son in savat.items():
    jami+=son*menyu[nom]

print("Umumiy summa:", jami)