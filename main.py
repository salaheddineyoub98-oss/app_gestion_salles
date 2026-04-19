from Data.dao_salle import DataSalle
from models.salle import Salle

dao = DataSalle()

conn = dao.get_connection()
print("Connexion OK")
conn.close()

s = Salle("A1", "Salle 250", "Lab", 30)
dao.insert_salle(s)

s.libelle = "Salle modifiee"
dao.update_salle(s)

res = dao.get_salle("A1")
if res:
    res.afficher_infos()

liste = dao.get_salles()
for x in liste:
    x.afficher_infos()

dao.delete_salle("A1")