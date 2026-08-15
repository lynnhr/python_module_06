"""Potions brewed out of the four fundamental elements.

Reaching the four elements requires the two import pathways at once:

* ``from elements import ...`` is an **absolute** import. It starts from the
  root of the search path, so it resolves to the ``elements.py`` file at the
  root of the project, *not* to the sibling ``alchemy/elements.py``.
* ``from .elements import ...`` is a **relative** import. The leading dot
  means "the package I belong to", so it resolves to ``alchemy/elements.py``.
"""

from elements import create_fire, create_water

from .elements import create_air, create_earth


def healing_potion() -> str:
    """Brew a healing potion out of the earth and air elements."""
    return (
        f"Healing potion brewed with '{create_earth()}'"
        f" and '{create_air()}'"
    )


def strength_potion() -> str:
    """Brew a strength potion out of the fire and water elements."""
    return (
        f"Strength potion brewed with '{create_fire()}'"
        f" and '{create_water()}'"
    )
