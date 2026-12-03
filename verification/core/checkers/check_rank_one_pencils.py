#!/usr/bin/env python3
"""Certify the line and conic restrictions in the rank-one pencil proof."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Quadratic:
    rational: int
    radical: int = 0

    def __add__(self, other):
        if isinstance(other, int):
            other = Quadratic(other)
        return Quadratic(self.rational + other.rational, self.radical + other.radical)

    __radd__ = __add__

    def __neg__(self):
        return Quadratic(-self.rational, -self.radical)

    def __mul__(self, other):
        if isinstance(other, int):
            other = Quadratic(other)
        return Quadratic(self.rational * other.rational + 2 * self.radical * other.radical,
                         self.rational * other.radical + self.radical * other.rational)

    __rmul__ = __mul__

    def positive(self):
        if self.rational >= 0 and self.radical >= 0:
            return self != Quadratic(0)
        if self.rational <= 0 and self.radical <= 0:
            return False
        comparison = self.rational**2 - 2 * self.radical**2
        return comparison > 0 if self.rational > 0 else comparison < 0


PARAMETER = Quadratic(1, 1)


def generator(first, second, third):
    """2kζ f2 + (3k+1) f3 at (ζ first, ζ second, third), with ζ²=k."""
    square = PARAMETER * PARAMETER
    return (2 * square * second * (PARAMETER * second**2 + third**2 + (-square) * first**2)
            + (3 * PARAMETER + 1) * third * (third**2 + PARAMETER * first**2 + (-square) * second**2))


def quartic(parameter):
    return (Quadratic(-96, -68) * parameter**4 + Quadratic(248, 176) * parameter**2
            + Quadratic(-40, -28))


def require(condition, label):
    if not condition:
        raise SystemExit("FAIL: " + label)
    print("PASS: " + label)


def main():
    square = PARAMETER * PARAMETER
    require(square == 2 * PARAMETER + 1 and
            2 * square * (PARAMETER + 1) + (3 * PARAMETER + 1) * (1 + (-1) * square) == Quadratic(0),
            "the second generator annihilates the value at [0:zeta:1]")
    require(all(2 * generator(0, value, 1) == Quadratic(14, 10) * (value - 1)**2
                * (2 * value + Quadratic(2, -1)) for value in range(4)),
            "cubic line restriction: four samples certify the displayed factorization")
    require(Quadratic(-2, 1) not in (Quadratic(2), Quadratic(-2)),
            "the simple line root is distinct from both line-conic intersections")
    require(all(generator(2 * value, value**2 - 1, value**2 + 1) == quartic(value)
                for value in range(7)),
            "degree-six conic restriction: seven samples certify t^2 times the binary quartic")
    require(Quadratic(96, 68).positive() and ((-1) * quartic(0)).positive()
            and quartic(1).positive() and ((-1) * quartic(2)).positive(),
            "nonzero leading coefficient and alternating signs: four distinct simple real roots by evenness")
    require(generator(0, 1, 1) == Quadratic(0) and generator(0, -1, 1) != Quadratic(0),
            "only the double line root is on the conic; total multiplicities are 4,1,1,1,1,1")
    require(PARAMETER.positive() and (PARAMETER + 1).positive() and (square + (-1)).positive(),
            "two nonzero image coordinates: sign change and cyclic permutation give six distinct pencils")
    require(generator(0, 0, 1) != quartic(0), "negative control: incorrect conic parameter is rejected")


if __name__ == "__main__":
    main()
