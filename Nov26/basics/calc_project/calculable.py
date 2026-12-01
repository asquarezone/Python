from typing import Protocol


class Calulable(Protocol):
    def calculate(self, **kwargs) -> float:
        pass


class Addition:
    def calculate(self, **kwargs) -> float:
        """Add two numbers.

        Args:
            **kwargs: Must contain `a` and `b`.

        Returns:
            float: Sum of a and b.

        Example:
            >>> Addition().calculate(a=10, b=5)
            15
        """
        return kwargs["a"] + kwargs["b"]


class Multiplication:
    def calculate(self, **kwargs) -> float:
        """Multiply two numbers.

        Args:
            **kwargs: Must contain `a` and `b`.

        Returns:
            float: Product of a and b.

        Example:
            >>> Multiplication().calculate(a=10, b=5)
            50
        """
        return kwargs["a"] * kwargs["b"]


class Division:
    def calculate(self, **kwargs) -> float:
        """Divide two numbers.

        Args:
            **kwargs: Must contain `a` and `b`. `b` cannot be zero.

        Returns:
            float: Quotient of a and b.

        Example:
            >>> Division().calculate(a=10, b=5)
            2
        """
        return kwargs["a"] / kwargs["b"]


class Modulus:
    def calculate(self, **kwargs) -> float:
        """Calculate the remainder of a division.

        Args:
            **kwargs: Must contain `a` and `b`.

        Returns:
            float: Remainder of a divided by b.

        Example:
            >>> Modulus().calculate(a=10, b=3)
            1
        """
        return kwargs["a"] % kwargs["b"]


class SimpleInterest:
    def calculate(self, **kwargs) -> float:
        """Calculate simple interest.

        Formula:
            SI = (P * R * T) / 100

        Args:
            **kwargs: Must contain:
                p: Principal amount.
                r: Annual interest rate (percentage).
                t: Time in years.

        Returns:
            float: Simple interest.

        Example:
            >>> SimpleInterest().calculate(p=10000, r=5, t=2)
            1000
        """
        p = kwargs["p"]
        r = kwargs["r"]
        t = kwargs["t"]

        return (p * r * t) / 100


class CompoundInterest:
    def calculate(self, **kwargs) -> float:
        """Calculate compound interest.

        Formula:
            CI = P * (1 + R/100)**T - P

        Args:
            **kwargs: Must contain:
                p: Principal amount.
                r: Annual interest rate (percentage).
                t: Time in years.

        Returns:
            float: Compound interest earned.

        Example:
            >>> CompoundInterest().calculate(p=10000, r=5, t=2)
            1025.0
        """
        p = kwargs["p"]
        r = kwargs["r"]
        t = kwargs["t"]

        amount = p * (1 + r / 100) ** t

        return amount - p