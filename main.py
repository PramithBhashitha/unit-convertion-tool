import sys
from pint import UnitRegistry, UndefinedUnitError, DimensionalityError


class UnitConverterEngine:
    """Handles the unit conversions using Pint."""

    def __init__(self):
        # Initialize Pint's UnitRegistry (best practice: create one instance)
        self.ureg = UnitRegistry()

    def convert(self, amount: float, from_unit: str, to_unit: str) -> str:
        """Converts a value from one unit to another."""
        # Create a quantity object combining amount and source unit
        quantity = amount * self.ureg(from_unit)

        # Perform conversion
        converted_quantity = quantity.to(to_unit)

        # Format output (e.g., 2 decimal places)
        return f"{amount} {from_unit} = {converted_quantity.magnitude:.2f} {converted_quantity.units}"


class ConverterCLI:
    """Handles user input, interactions, and console output."""

    def __init__(self):
        self.engine = UnitConverterEngine()

    def parse_input(self, user_input: str):
        """Validates and parses raw text input like '10 km to miles'."""
        parts = user_input.strip().split()

        if len(parts) != 4 or parts[2].lower() != "to":
            raise ValueError("Format must be: <amount> <from_unit> to <to_unit>")

        amount = float(parts[0])
        from_unit = parts[1]
        to_unit = parts[3]

        return amount, from_unit, to_unit

    def run(self):
        """Main application loop."""
        print("--- Unit Converter CLI ---")
        print("Usage: <amount> <from_unit> to <to_unit> (e.g., '100 degC to degF')")
        print("Type 'exit' or 'quit' to close.\n")

        while True:
            try:
                user_input = input("convert > ").strip()
                if user_input.lower() in ["exit", "quit"]:
                    print("Goodbye!")
                    break

                if not user_input:
                    continue

                # Parse and execute
                amount, from_unit, to_unit = self.parse_input(user_input)
                result = self.engine.convert(amount, from_unit, to_unit)
                print(f"Result: {result}\n")

            except ValueError as ve:
                print(f"Input Error: {ve}\n")
            except UndefinedUnitError as uue:
                print(f"Unit Error: Unrecognized unit in query. ({uue})\n")
            except DimensionalityError as de:
                print(f"Conversion Error: Incompatible units. ({de})\n")
            except Exception as e:
                print(f"Unexpected Error: {e}\n")


# Entry point
if __name__ == "__main__":
    app = ConverterCLI()
    app.run()