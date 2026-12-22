"""Exceptions personnalisées pour la gestion des résultats académiques."""


class ResultatsAcademiquesError(Exception):
    """Exception de base du module de gestion des résultats."""


class NoteInvalideError(ResultatsAcademiquesError):
    """Levée lorsqu'une note est hors de l'intervalle [0, 20]."""


class ListeNotesVideError(ResultatsAcademiquesError):
    """Levée lorsqu'on tente de calculer une moyenne sur une liste vide."""


class EtudiantIntrouvableError(ResultatsAcademiquesError):
    """Levée lorsqu'un étudiant recherché n'existe pas."""
