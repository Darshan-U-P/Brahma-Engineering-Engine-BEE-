"""
Brahma Engineering Engine (BEE)

core.exceptions

Custom exceptions used throughout the engine.

Version:
    v0.1

Author:
    Brahma Engineering Engine
"""


class BEEError(Exception):
    """
    Base exception for all BEE errors.

    Every custom exception in the engine should inherit from this class.
    """

    pass


class ParameterError(BEEError):
    """
    Base exception for parameter-related errors.
    """

    pass


class InvalidParameterTypeError(ParameterError):
    """
    Raised when an unsupported parameter type is supplied.
    """

    pass


class ParameterValidationError(ParameterError):
    """
    Raised when a parameter fails validation.
    """

    pass


class ParameterRangeError(ParameterValidationError):
    """
    Raised when a parameter value is outside the allowed range.
    """

    pass


class MissingRequiredParameterError(ParameterValidationError):
    """
    Raised when a required parameter has no value.
    """

    pass


class ImmutableParameterError(ParameterError):
    """
    Raised when attempting to modify an immutable parameter.
    """

    pass


class SerializationError(BEEError):
    """
    Raised when serialization or deserialization fails.
    """

    pass