"""
Brahma Engineering Engine (BEE)

core.parameter

Defines the engineering Parameter object used throughout the engine.

Version:
    v0.1
"""

from __future__ import annotations

from dataclasses import dataclass
from random import randint, uniform
from typing import Any, Optional

from .types import ParameterType
from .validator import ParameterValidator
from .exceptions import ImmutableParameterError


@dataclass(slots=True)
class Parameter:
    """
    Represents one engineering parameter.
    """

    name: str
    parameter_type: ParameterType

    description: str = ""

    unit: str = ""

    value: Any = None

    default: Any = None

    minimum: Optional[float] = None

    maximum: Optional[float] = None

    step: Optional[float] = None

    required: bool = True

    mutable: bool = True

    def __post_init__(self):

        if self.value is None:
            self.value = self.default

        self.validate()

    def validate(self):

        ParameterValidator.validate(
            value=self.value,
            parameter_type=self.parameter_type,
            required=self.required,
            minimum=self.minimum,
            maximum=self.maximum,
            name=self.name,
        )

    def set_value(self, value: Any):

        if not self.mutable:
            raise ImmutableParameterError(
                f"'{self.name}' is immutable."
            )

        ParameterValidator.validate(
            value=value,
            parameter_type=self.parameter_type,
            required=self.required,
            minimum=self.minimum,
            maximum=self.maximum,
            name=self.name,
        )

        self.value = value

    def reset(self):

        self.value = self.default

    def randomize(self):

        if self.parameter_type == ParameterType.INTEGER:

            self.value = randint(
                int(self.minimum),
                int(self.maximum),
            )

        elif self.parameter_type == ParameterType.FLOAT:

            self.value = uniform(
                float(self.minimum),
                float(self.maximum),
            )

    def to_dict(self):

        return {
            "name": self.name,
            "type": self.parameter_type.name,
            "description": self.description,
            "unit": self.unit,
            "value": self.value,
            "default": self.default,
            "minimum": self.minimum,
            "maximum": self.maximum,
            "step": self.step,
            "required": self.required,
            "mutable": self.mutable,
        }

    def __str__(self):

        return (
            f"{self.name}: "
            f"{self.value} {self.unit}"
        )