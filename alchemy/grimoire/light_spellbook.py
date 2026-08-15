"""The light spellbook: records spells made of harmless ingredients.

``light_spellbook`` needs ``light_validator`` to decide whether a spell is
worth recording, and ``light_validator`` needs the list of allowed
ingredients that lives here: the two modules depend on each other. The cycle
is broken on the validator side, where the import is deferred until the
function actually runs. See ``light_validator.py``.
"""

from .light_validator import validate_ingredients


def light_spell_allowed_ingredients() -> list[str]:
    """List the ingredients light magic is allowed to use."""
    return ["earth", "air", "fire", "water"]


def light_spell_record(spell_name: str, ingredients: str) -> str:
    """Record a light spell, or reject it if its ingredients are wrong."""
    report = validate_ingredients(ingredients)
    status = "rejected" if "INVALID" in report else "recorded"
    return f"Spell {status}: {spell_name} ({report})"
