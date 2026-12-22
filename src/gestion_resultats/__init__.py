"""Package principal de gestion des résultats académiques."""

from .calculs import moyenne_generale, trouver_etudiant
from .etudiant import Etudiant
from .exceptions import (
    EtudiantIntrouvableError,
    ListeNotesVideError,
    NoteInvalideError,
    ResultatsAcademiquesError,
)

__all__ = [
    "Etudiant",
    "ResultatsAcademiquesError",
    "NoteInvalideError",
    "ListeNotesVideError",
    "EtudiantIntrouvableError",
    "trouver_etudiant",
    "moyenne_generale",
]
