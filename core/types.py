"""
Brahma Engineering Engine (BEE)

core.types

Defines all supported engineering parameter types.

Every Parameter inside the system must use one of these types.

Version:
    v0.1

Author:
    Brahma Engineering Engine
"""

from enum import Enum, auto


class ParameterType(Enum):
    """
    Supported parameter types.
    """

    INTEGER = auto()
    FLOAT = auto()
    STRING = auto()
    BOOLEAN = auto()
    ENUM = auto()

    def __str__(self) -> str:
        return self.name