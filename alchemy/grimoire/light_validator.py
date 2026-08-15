"""Validation of the ingredients of a light spell.

``light_spellbook`` already imports this module at the top of its body, so
importing it back here at the top of *this* body would close the loop and
explode exactly like the dark pair does.

The cure used here is the **deferred import**: the import is moved inside
the function, so it only runs when the function is called, long after both
modules are fully initialised. Two other classic cures:

* move the shared piece (the allowed ingredients) into a third module both
  modules import, so nothing points back;
* merge the two modules, if the split was artificial in the first place.
"""


def validate_ingredients(ingredients: str) -> str:
    """Tell whether the ingredients hold at least one allowed ingredient."""
    from .light_spellbook import light_spell_allowed_ingredients

    lowered = ingredients.lower()
    allowed = light_spell_allowed_ingredients()
    valid = any(ingredient in lowered for ingredient in allowed)
    return f"{ingredients} - {'VALID' if valid else 'INVALID'}"
