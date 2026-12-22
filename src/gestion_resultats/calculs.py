"""Fonctions utilitaires de recherche et de calcul sur les étudiants."""

from .etudiant import Etudiant
from .exceptions import EtudiantIntrouvableError, ListeNotesVideError


def trouver_etudiant(etudiants: list[Etudiant], identifiant: str) -> Etudiant:
    """Recherche un étudiant par identifiant ou lève EtudiantIntrouvableError."""
    for etudiant in etudiants:
        if etudiant.identifiant == identifiant:
            return etudiant
    raise EtudiantIntrouvableError(f"Étudiant introuvable : {identifiant}")


def moyenne_generale(etudiants: list[Etudiant]) -> float:
    """Calcule la moyenne des moyennes des étudiants ayant au moins une note."""
    moyennes: list[float] = []
    for etudiant in etudiants:
        try:
            moyennes.append(etudiant.calculer_moyenne())
        except ListeNotesVideError:
            continue

    if not moyennes:
        raise ListeNotesVideError("Aucune note disponible pour calculer la moyenne générale.")
    return round(sum(moyennes) / len(moyennes), 2)
