from services.services_salle import ServiceSalle
from models.salle import Salle


service = ServiceSalle()
s = Salle("C1", "Salle test", "Lab", 20)
res, msg = service.ajouter_salle(s)
print(msg)
s.libelle = "Salle modifiee"
res, msg = service.modifier_salle(s)
print(msg)
salle = service.rechercher_salle("C1")
if salle:
    salle.afficher_infos()
for x in service.recuperer_salles():
    x.afficher_infos()
service.supprimer_salle("C1")