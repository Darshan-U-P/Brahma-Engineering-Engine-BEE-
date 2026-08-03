"""
Brahma Engineering Engine (BEE)

tests.test_parameter

Unit tests for Parameter.

Version:
    v0.1
"""

import pytest

from core.parameter import Parameter
from core.types import ParameterType
from core.exceptions import (
    ParameterRangeError,
    InvalidParameterTypeError,
    ImmutableParameterError,
)


def test_parameter_creation():

    parameter = Parameter(
        name="Motor KV",
        parameter_type=ParameterType.INTEGER,
        minimum=800,
        maximum=2500,
        default=1200,
        unit="KV",
    )

    assert parameter.value == 1200
    assert parameter.minimum == 800
    assert parameter.maximum == 2500
    assert parameter.unit == "KV"


def test_set_valid_value():

    parameter = Parameter(
        name="Motor KV",
        parameter_type=ParameterType.INTEGER,
        minimum=800,
        maximum=2500,
        default=1200,
    )

    parameter.set_value(1800)

    assert parameter.value == 1800


def test_value_below_minimum():

    parameter = Parameter(
        name="Motor KV",
        parameter_type=ParameterType.INTEGER,
        minimum=800,
        maximum=2500,
        default=1200,
    )

    with pytest.raises(ParameterRangeError):
        parameter.set_value(600)


def test_value_above_maximum():

    parameter = Parameter(
        name="Motor KV",
        parameter_type=ParameterType.INTEGER,
        minimum=800,
        maximum=2500,
        default=1200,
    )

    with pytest.raises(ParameterRangeError):
        parameter.set_value(3000)


def test_invalid_type():

    parameter = Parameter(
        name="Motor KV",
        parameter_type=ParameterType.INTEGER,
        minimum=800,
        maximum=2500,
        default=1200,
    )

    with pytest.raises(InvalidParameterTypeError):
        parameter.set_value("fast")


def test_reset():

    parameter = Parameter(
        name="Motor KV",
        parameter_type=ParameterType.INTEGER,
        minimum=800,
        maximum=2500,
        default=1200,
    )

    parameter.set_value(1500)
    parameter.reset()

    assert parameter.value == 1200


def test_randomize():

    parameter = Parameter(
        name="Motor KV",
        parameter_type=ParameterType.INTEGER,
        minimum=800,
        maximum=2500,
        default=1200,
    )

    parameter.randomize()

    assert 800 <= parameter.value <= 2500


def test_to_dict():

    parameter = Parameter(
        name="Motor KV",
        parameter_type=ParameterType.INTEGER,
        minimum=800,
        maximum=2500,
        default=1200,
        unit="KV",
    )

    data = parameter.to_dict()

    assert data["name"] == "Motor KV"
    assert data["type"] == "INTEGER"
    assert data["unit"] == "KV"


def test_immutable_parameter():

    parameter = Parameter(
        name="Motor KV",
        parameter_type=ParameterType.INTEGER,
        minimum=800,
        maximum=2500,
        default=1200,
        mutable=False,
    )

    with pytest.raises(ImmutableParameterError):
        parameter.set_value(1500)