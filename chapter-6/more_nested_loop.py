tables=['customer','orders','products','prices']
columns=['id','create_date']
for t in tables:
     for c in columns:
        print(f"Select count(*) from {t} where {c} IS Null")