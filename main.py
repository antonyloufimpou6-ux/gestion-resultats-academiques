"""Point d'entrée de l'application de gestion des résultats académiques."""

import logging
from pathlib import Path
import sys

RACINE = Path(__file__).resolve().parent
sys.path.insert(0, str(RACINE / "src"))

from gestion_resultats import (
    Etudiant,
    EtudiantIntrouvableError,
    ListeNotesVideError,
    NoteInvalideError,
    moyenne_generale,
    trouver_etudiant,
)


def configurer_journalisation() -> logging.Logger:
    """Configure l'enregistrement des événements dans logs/application.log."""
    log_dir = RACINE / "logs"
    log_dir.mkdir(parents=True, exist_ok=True)
    log_file = log_dir / "application.log"

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        handlers=[
            logging.FileHandler(log_file, encoding="utf-8"),
            logging.StreamHandler(),
        ],
    )
    return logging.getLogger("gestion_resultats")


def main() -> None:
    """Exécute une démonstration des fonctionnalités et de la gestion d'erreurs."""
    logger = configurer_journalisation()
    logger.info("Démarrage de l'application.")

    etudiants = [
        Etudiant("ETU001", "Alice Mavoungou", "Cybersécurité", [14, 16, 15]),
        Etudiant("ETU002", "Brice Loemba", "Réseaux", []),
    ]

    for etu in etudiants:
        print(etu.afficher_infos())
        try:
            moy = etu.calculer_moyenne()
            logger.info("Moyenne calculée pour %s : %.2f", etu.identifiant, moy)
        except ListeNotesVideError as exc:
            logger.warning(str(exc))

    try:
        Etudiant("ETU003", "Chloé Nkounkou", "IA", [12, 24])
    except NoteInvalideError as exc:
        logger.error("Refus d'inscription : %s", exc)

    try:
        trouver_etudiant(etudiants, "ETU999")
    except EtudiantIntrouvableError as exc:
        logger.error("Recherche échouée : %s", exc)

    try:
        mg = moyenne_generale(etudiants)
        print(f"Moyenne générale : {mg:.2f}/20")
        logger.info("Moyenne générale : %.2f", mg)
    except ListeNotesVideError as exc:
        logger.warning(str(exc))

    logger.info("Fin de l'application.")


if __name__ == "__main__":
    main()
