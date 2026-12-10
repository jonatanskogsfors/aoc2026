import pytest

from aoc2026.point2d import Point2D


@pytest.mark.parametrize(
    "given_point_a, given_point_b, expected_point",
    (
        (Point2D(0, 0), Point2D(0, 0), Point2D(0, 0)),
        (Point2D(1, 2), Point2D(3, 4), Point2D(4, 6)),
        (Point2D(-1, -2), Point2D(3, 4), Point2D(2, 2)),
        (Point2D(-1, -2), Point2D(-3, -4), Point2D(-4, -6)),
    ),
)
def test_point_addition(given_point_a, given_point_b, expected_point):
    point_c = given_point_a + given_point_b
    assert point_c == expected_point


@pytest.mark.parametrize(
    "given_point_a, given_point_b, expected_point",
    (
        (Point2D(0, 0), Point2D(0, 0), Point2D(0, 0)),
        (Point2D(4, 3), Point2D(1, 2), Point2D(3, 1)),
        (Point2D(-1, -2), Point2D(3, 4), Point2D(-4, -6)),
        (Point2D(-1, -2), Point2D(-4, -3), Point2D(3, 1)),
    ),
)
def test_point_subtraction(given_point_a, given_point_b, expected_point):
    point_c = given_point_a - given_point_b
    assert point_c == expected_point


@pytest.mark.parametrize(
    "given_point_a, given_b, expected_point",
    (
        (Point2D(1, 2), 1, Point2D(1, 2)),
        (Point2D(2, 4), 2, Point2D(1, 2)),
    ),
)
def test_point_division(given_point_a, given_b, expected_point):
    point_c = given_point_a / given_b
    assert point_c == expected_point


@pytest.mark.parametrize(
    "given_point_a, given_point_b, expected_point",
    (
        (Point2D(0, 0), Point2D(0, 0), Point2D(0, 0)),
        (Point2D(1, 2), Point2D(3, 4), Point2D(2, 3)),
        (Point2D(-1, -2), Point2D(1, 2), Point2D(0, 0)),
    ),
)
def test_between_points(given_point_a, given_point_b, expected_point):
    point_c = given_point_a ^ given_point_b
    assert point_c == expected_point
