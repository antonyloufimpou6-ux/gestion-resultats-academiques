"""Définition de la classe Etudiant avec validation des notes."""

from dataclasses import dataclass, field
from .exceptions import ListeNotesVideError, NoteInvalideError


def valider_note(note: float) -> float:
    """Vérifie qu'une note est comprise entre 0 et 20 inclus."""
    if not isinstance(note, (int, float)) or isinstance(note, bool):
        raise NoteInvalideError(f"Note invalide (type non numérique) : {note}")
    if note < 0 or note > 20:
        raise NoteInvalideError(f"Note hors limites [0, 20] : {note}")
    return float(note)


@dataclass
class Etudiant:
    """Représente un étudiant et ses notes académiques."""

    identifiant: str
    nom: str
    filiere: str
    notes: list[float] = field(default_factory=list)

    def __post_init__(self) -> None:
        """Valide toutes les notes fournies à l'initialisation."""
        self.notes = [valider_note(n) for n in self.notes]

    def ajouter_note(self, note: float) -> None:
        """Ajoute une note valide à la liste de l'étudiant."""
        self.notes.append(valider_note(note))

    def calculer_moyenne(self) -> float:
        """Calcule la moyenne des notes ou lève ListeNotesVideError."""
        if not self.notes:
            raise ListeNotesVideError(
                f"Aucune note disponible pour l'étudiant {self.identifiant} ({self.nom})."
            )
        return round(sum(self.notes) / len(self.notes), 2)

    def afficher_infos(self) -> str:
        """Retourne une chaîne formatée avec les informations de l'étudiant."""
        try:
            moyenne = f"{self.calculer_moyenne():.2f}/20"
        except ListeNotesVideError:
            moyenne = "Aucune note"
        return (
            f"[{self.identifiant}] {self.nom} | Filière : {self.filiere} | "
            f"Notes : {self.notes} | Moyenne : {moyenne}"
        )
