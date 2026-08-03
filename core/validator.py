"""
Brahma Engineering Engine (BEE)

core.validator

Validation utilities for engineering parameters.

Version:
    v0.1

Author:
    Brahma Engineering Engine
"""

from __future__ import annotations

from typing import Any, Optional

from .types import ParameterType
from .exceptions import (
    InvalidParameterTypeError,
    ParameterRangeError,
    MissingRequiredParameterError,
)


class ParameterValidator:
    """
    Static validation methods used by Parameter.

    This class contains no state.
    """

    @staticmethod
    def validate_required(
        value: Any,
        required: bool,
        name: str,
    ) -> None:
        """
        Validate required values.
        """

        if required and value is None:
            raise MissingRequiredParameterError(
                f"'{name}' is required."
            )

    @staticmethod
    def validate_type(
        value: Any,
        parameter_type: ParameterType,
        name: str,
    ) -> None:
        """
        Validate value type.
        """

        if value is None:
            return

        valid = False

        match parameter_type:

            case ParameterType.INTEGER:
                valid = isinstance(value, int) and not isinstance(value, bool)

            case ParameterType.FLOAT:
                valid = isinstance(value, (int, float)) and not isinstance(value, bool)

            case ParameterType.STRING:
                valid = isinstance(value, str)

            case ParameterType.BOOLEAN:
                valid = isinstance(value, bool)

            case ParameterType.ENUM:
                valid = isinstance(value, str)

            case _:
                raise InvalidParameterTypeError(
                    f"Unsupported parameter type: {parameter_type}"
                )

        if not valid:
            raise InvalidParameterTypeError(
                f"'{name}' expects {parameter_type.name}."
            )

    @staticmethod
    def validate_range(
        value: Any,
        minimum: Optional[float],
        maximum: Optional[float],
        name: str,
    ) -> None:
        """
        Validate numeric range.
        """

        if value is None:
            return

        if minimum is not None and value < minimum:
            raise ParameterRangeError(
                f"'{name}' must be >= {minimum}."
            )

        if maximum is not None and value > maximum:
            raise ParameterRangeError(
                f"'{name}' must be <= {maximum}."
            )

    @classmethod
    def validate(
        cls,
        *,
        value: Any,
        parameter_type: ParameterType,
        required: bool,
        minimum: Optional[float],
        maximum: Optional[float],
        name: str,
    ) -> None:
        """
        Execute the complete validation pipeline.
        """

        cls.validate_required(value, required, name)
        cls.validate_type(value, parameter_type, name)
        cls.validate_range(value, minimum, maximum, name)