"""EXERCICE : compléter le validateur de rapports Claude Code."""
class AuditValidationError(ValueError):
    pass


def validate_envelope(payload: object) -> dict:
    # TODO 1 : refuser une enveloppe qui n'est pas un dictionnaire.
    # TODO 2 : extraire payload["structured_output"] ; le champ doit être un dict.
    # TODO 3 : vérifier project, status et findings.
    # TODO 4 : valider chaque constat et les niveaux de gravité.
    # TODO 5 : refuser les identifiants en double.
    # TODO 6 : renvoyer un objet normalisé sans modifier payload.
    raise NotImplementedError("Compléter validate_envelope")
