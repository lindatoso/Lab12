from database.dao import DAO

d = DAO()

'''magazzini = d.get_all_magazzini()
for m in magazzini:
    print(m)'''

rotte = d.read_rotte_per_year(2000)
for r in rotte:
    print(r)