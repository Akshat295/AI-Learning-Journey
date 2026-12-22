
# DAY 10 - OBJECT ORIENTED PROGRAMMING IN PYTHON

from abc import ABC, abstractmethod
from dataclasses import dataclass, field


# ==========================================
# ASSIGNMENT 1 - EMPLOYEE MANAGEMENT
# ==========================================

class Employee:

    company = "Complynz"

    def __init__(self, name, employee_id, salary):
        self.name = name
        self.employee_id = employee_id
        self.salary = salary

    # Instance method
    def display_details(self):
        print(f"Name: {self.name}")
        print(f"Employee ID: {self.employee_id}")
        print(f"Salary: {self.salary}")
        print(f"Company: {self.company}")

    # Class method
    @classmethod
    def change_company(cls, new_company):
        cls.company = new_company

    # Static method
    @staticmethod
    def validate_salary(salary):
        return salary > 0


employee1 = Employee("Akshat", 101, 21000)
employee2 = Employee("Rahul", 102, 25000)
employee3 = Employee("Jay", 103, 30000)

print("\n--- Assignment 1 ---")

employee1.display_details()

Employee.change_company("Microsoft")

print("\nAfter changing company:")
employee2.display_details()

print("Valid salary:", Employee.validate_salary(25000))
print("Invalid salary:", Employee.validate_salary(-5000))


# ==========================================
# ASSIGNMENT 2 - INHERITANCE
# ==========================================

class EmployeeBase:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display_details(self):
        print(f"Name: {self.name}")
        print(f"Salary: {self.salary}")


class Developer(EmployeeBase):

    def __init__(self, name, salary, programming_language):
        super().__init__(name, salary)
        self.programming_language = programming_language

    def display_details(self):
        print("\nDeveloper Details")
        super().display_details()
        print(f"Language: {self.programming_language}")


class Manager(EmployeeBase):

    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size

    def display_details(self):
        print("\nManager Details")
        super().display_details()
        print(f"Team Size: {self.team_size}")


print("\n--- Assignment 2 ---")

developer = Developer("Akshat", 21000, "Python")
manager = Manager("Rahul", 50000, 8)

developer.display_details()
manager.display_details()


# ==========================================
# ASSIGNMENT 3 - POLYMORPHISM / DUCK TYPING
# ==========================================

class PDFDocument:

    def extract_text(self):
        return "Extracting text from PDF"


class WordDocument:

    def extract_text(self):
        return "Extracting text from Word document"


class TextDocument:

    def extract_text(self):
        return "Extracting text from TXT file"


def process_document(document):
    return document.extract_text()


print("\n--- Assignment 3 ---")

documents = [
    PDFDocument(),
    WordDocument(),
    TextDocument()
]

for document in documents:
    print(process_document(document))


# ==========================================
# ASSIGNMENT 4 - ABSTRACTION
# ==========================================

class LLMProvider(ABC):

    @abstractmethod
    def generate(self, prompt):
        pass


class OpenAIProvider(LLMProvider):

    def generate(self, prompt):
        return f"OpenAI generated response for: {prompt}"


class GeminiProvider(LLMProvider):

    def generate(self, prompt):
        return f"Gemini generated response for: {prompt}"


print("\n--- Assignment 4 ---")

openai = OpenAIProvider()
gemini = GeminiProvider()

print(openai.generate("Explain RAG"))
print(gemini.generate("Explain RAG"))


# ==========================================
# ASSIGNMENT 5 - COMPOSITION
# ==========================================

class LLMClient:

    def generate(self, prompt):
        return f"AI generated answer for: {prompt}"


class Database:

    def save_response(self, question, response):
        print(f"Saving response for question: {question}")
        print(f"Saved response: {response}")


class AIApplication:

    def __init__(self, llm_client, database):
        self.llm_client = llm_client
        self.database = database

    def answer_question(self, question):
        response = self.llm_client.generate(question)

        self.database.save_response(question, response)

        return response


print("\n--- Assignment 5 ---")

llm_client = LLMClient()
database = Database()

application = AIApplication(llm_client, database)

answer = application.answer_question("What is machine learning?")

print("Final Answer:", answer)


# ==========================================
# ASSIGNMENT 6 - MAGIC METHODS
# ==========================================

class Vector:

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented

        return Vector(
            self.x + other.x,
            self.y + other.y
        )

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

    def __eq__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented

        return self.x == other.x and self.y == other.y


print("\n--- Assignment 6 ---")

v1 = Vector(2, 3)
v2 = Vector(4, 5)
v3 = Vector(6, 8)

print("Vector addition:", v1 + v2)
print("Vector equality:", (v1 + v2) == v3)


# ==========================================
# ASSIGNMENT 7 - PROPERTIES
# ==========================================

class BankAccount:

    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):

        if value < 0:
            raise ValueError("Balance cannot be negative")

        self._balance = value


print("\n--- Assignment 7 ---")

account = BankAccount("Akshat", 10000)

print("Account holder:", account.account_holder)
print("Balance:", account.balance)

account.balance = 15000

print("Updated balance:", account.balance)

# Uncomment to test validation:
# account.balance = -5000


# ==========================================
# ASSIGNMENT 8 - DATACLASSES
# ==========================================

@dataclass
class Document:

    document_id: int
    filename: str
    content: str
    metadata: dict = field(default_factory=dict)


print("\n--- Assignment 8 ---")

document1 = Document(
    101,
    "resume.pdf",
    "Resume content"
)

document2 = Document(
    102,
    "report.pdf",
    "Report content"
)

document1.metadata["author"] = "Akshat"

print(document1)
print(document2)

print("Document 1 metadata:", document1.metadata)
print("Document 2 metadata:", document2.metadata)
