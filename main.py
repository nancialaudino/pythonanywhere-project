# main.py
from repertoire import Repertoire, Personne, Contact, Adresse

# Criar endereços
adresse1 = Adresse("10 rue de Paris", "75001", "Paris")
adresse2 = Adresse("20 avenue Lyon", "69002", "Lyon")

# Criar contatos
contact1 = Contact("0123456789", "alice.dupont@email.com", adresse1)
contact2 = Contact("0987654321", "bob.martin@email.com", adresse2)

# Criar pessoas
personne1 = Personne("Dupont", "Alice", "01/01/1990", contact1)
personne2 = Personne("Martin", "Bob", "15/05/1985", contact2)

# Criar répertoire
repertoire = Repertoire([personne1, personne2])

# Função para exibição legível
def afficher_repertoire(rep: Repertoire):
    for p in rep.personnes:
        print(f"{p.prenom} {p.nom}, né(e) le {p.date_naissance}")
        print(f"  Téléphone: {p.contact.telephone}")
        print(f"  Email: {p.contact.email}")
        print(f"  Adresse: {p.contact.adresse.rue}, {p.contact.adresse.code_postal} {p.contact.adresse.ville}")
        print("-" * 40)

# Imprimir o répertoire
afficher_repertoire(repertoire)

