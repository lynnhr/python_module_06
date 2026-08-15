"""The transmutation sub-package.

Re-exporting ``lead_to_gold`` here is what allows a user to write
``import alchemy.transmutation`` and then call
``alchemy.transmutation.lead_to_gold()`` without ever naming ``recipes``.
"""

from .recipes import lead_to_gold

__all__ = ["lead_to_gold"]
