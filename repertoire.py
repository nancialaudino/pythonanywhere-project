# repertoire.py
from dataclasses import dataclass

@dataclass
class Adresse:
    rue: str
    code_postal: str
    ville: str

@dataclass
class Contact:
    telephone: str
    email: str
    adresse: Adresse

@dataclass
class Personne:
    nom: str
    prenom: str
    date_naissance: str
    contact: Contact

@dataclass
class Repertoire:
    personnes: list[Personne]

