
import logging
from pathlib import Path


# ============================================================
# LOGGING CONFIGURATION
# ============================================================

BASE_DIR = Path(__file__).parent
LOG_FILE = BASE_DIR / "app.log"

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)

logger = logging.getLogger(__name__)


# ============================================================
# ASSIGNMENT 1: BASIC EXCEPTION HANDLING
# ============================================================

def calculator():
    print("\n--- Assignment 1: Calculator ---")

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        operation = input(
            "Enter operation (+, -, *, /): "
        ).strip()

        if operation == "+":
            result = num1 + num2

        elif operation == "-":
            result = num1 - num2

        elif operation == "*":
            result = num1 * num2

        elif operation == "/":
            result = num1 / num2

        else:
            raise ValueError("Unsupported operation.")

        print("Result:", result)

    except ValueError as error:
        print("Invalid input:", error)

    except ZeroDivisionError:
        print("Cannot divide by zero.")

    finally:
        print("Calculator execution completed.")


# ============================================================
# ASSIGNMENT 2: HANDLING MULTIPLE EXCEPTIONS
# ============================================================

def handle_multiple_exceptions():
    print("\n--- Assignment 2: Multiple Exceptions ---")

    numbers = [10, 20, 30]

    student = {
        "name": "Akshat",
        "age": 22
    }

    try:
        print("Number:", numbers[5])

    except IndexError as error:
        print("Index error:", error)

    try:
        print("Course:", student["course"])

    except KeyError as error:
        print("Key error:", error)


# ============================================================
# ASSIGNMENT 3: RAISING EXCEPTIONS
# ============================================================

def validate_age(age):

    if not isinstance(age, int) or isinstance(age, bool):
        raise TypeError("Age must be an integer.")

    if age < 0:
        raise ValueError("Age cannot be negative.")

    return age >= 18


def age_validation_demo():
    print("\n--- Assignment 3: Age Validation ---")

    try:
        age = int(input("Enter your age: "))

        if validate_age(age):
            print("You are an adult.")

        else:
            print("You are a minor.")

    except (TypeError, ValueError) as error:
        print("Validation error:", error)


# ============================================================
# ASSIGNMENT 4: CUSTOM EXCEPTIONS
# ============================================================

class AIApplicationError(Exception):
    """Base exception for AI application errors."""


class InvalidPromptError(AIApplicationError):
    """Raised when the prompt is empty or invalid."""


class PromptTooLongError(AIApplicationError):
    """Raised when the prompt exceeds the allowed length."""


def validate_prompt(prompt):

    if not isinstance(prompt, str):
        raise InvalidPromptError("Prompt must be a string.")

    if not prompt.strip():
        raise InvalidPromptError("Prompt cannot be empty.")

    if len(prompt) > 1000:
        raise PromptTooLongError(
            "Prompt cannot exceed 1000 characters."
        )

    return True


def custom_exception_demo():
    print("\n--- Assignment 4: Custom Exceptions ---")

    test_prompts = [
        "Explain Python exceptions",
        "",
        "A" * 1001
    ]

    for prompt in test_prompts:

        try:
            validate_prompt(prompt)
            print("Valid prompt:", prompt[:40])

        except InvalidPromptError as error:
            print("Invalid prompt:", error)

        except PromptTooLongError as error:
            print("Prompt too long:", error)


# ============================================================
# ASSIGNMENT 5: EXCEPTION CHAINING
# ============================================================

class InvalidInputError(Exception):
    """Raised when input cannot be converted to an integer."""


def convert_to_integer(value):

    try:
        return int(value)

    except ValueError as error:
        raise InvalidInputError(
            f"Cannot convert {value!r} into an integer."
        ) from error


def exception_chaining_demo():
    print("\n--- Assignment 5: Exception Chaining ---")

    values = ["100", "hello"]

    for value in values:

        try:
            result = convert_to_integer(value)
            print("Converted value:", result)

        except InvalidInputError as error:
            print("Conversion failed:", error)
            print("Original cause:", repr(error.__cause__))


# ============================================================
# ASSIGNMENT 6: LOGGING
# ============================================================

def logging_demo():
    print("\n--- Assignment 6: Logging ---")

    logger.debug("Debugging information")
    logger.info("Application started successfully")
    logger.warning("API response is slower than expected")

    try:
        result = 10 / 0

    except ZeroDivisionError:
        logger.exception("Division operation failed")

    logger.info("Logging demonstration completed")

    print("Check app.log for recorded logs.")


# ============================================================
# ASSIGNMENT 7: MINI AI APPLICATION
# ============================================================

class AIProviderError(AIApplicationError):
    """Raised when the AI provider fails."""


def generate_ai_response(prompt):

    logger.info("Received a prompt request")

    try:
        validate_prompt(prompt)

        logger.info("Prompt validation successful")

        # Simulating an AI provider response
        response = f"Simulated AI response for: {prompt}"

        logger.info("AI response generated successfully")

        return response

    except AIApplicationError:
        logger.exception("Prompt processing failed")
        raise

    except Exception as error:
        logger.exception("Unexpected AI provider failure")

        raise AIProviderError(
            "Unable to generate AI response."
        ) from error


def mini_ai_application():
    print("\n--- Assignment 7: Mini AI Application ---")

    prompts = [
        "Explain machine learning",
        "",
        "What is Python?"
    ]

    for prompt in prompts:

        try:
            response = generate_ai_response(prompt)
            print("\nAI:", response)

        except AIApplicationError as error:
            print("\nApplication error:", error)

    logger.info("Mini AI application execution completed")


# ============================================================
# MAIN FUNCTION
# ============================================================

def main():

    calculator()

    handle_multiple_exceptions()

    age_validation_demo()

    custom_exception_demo()

    exception_chaining_demo()

    logging_demo()

    mini_ai_application()


if __name__ == "__main__":
    main()
