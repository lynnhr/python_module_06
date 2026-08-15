"""The greatest recipe of them all: turning lead into gold.

This module deliberately reaches its ingredients through both pathways:

* **absolute**: ``from alchemy.potions import strength_potion`` spells out
  the whole path of the module, starting from the root of the search path.
  It reads the same wherever the importing file is, but it breaks as soon as
  the package is renamed or moved.
* **relative**: ``from ..elements import create_air`` climbs one package up
  (``..`` is ``alchemy``) and then goes down into ``elements``. It stays
  valid if the whole package is renamed, but only works inside a package.
"""

from alchemy.potions import strength_potion
from elements import create_fire

from ..elements import create_air


def lead_to_gold() -> str:
    """Transmute lead into gold."""
    return (
        "Recipe transmuting Lead to Gold:"
        f" brew '{create_air()}' and '{strength_potion()}'"
        f" mixed with '{create_fire()}'"
    )
