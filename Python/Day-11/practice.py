
import csv
import json
import pickle
from pathlib import Path


# Project paths
BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"


# --------------------------------------------------
# Assignment 1: Text File Processing
# --------------------------------------------------

def text_file_processing():
    print("\n--- Assignment 1: Text File Processing ---")

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    file_path = DATA_DIR / "sample.txt"

    initial_content = """Python is useful for AI Engineering.
File handling is an important concept.
We are learning JSON and CSV.
Python makes data processing easier.
Practice makes programming better."""

    file_path.write_text(initial_content, encoding="utf-8")

    content = file_path.read_text(encoding="utf-8")

    lines = content.splitlines()
    words = content.split()

    print("Initial content:\n", content)
    print("Total lines:", len(lines))
    print("Total words:", len(words))
    print("Total characters:", len(content))

    with file_path.open("a", encoding="utf-8") as file:
        file.write("\nLearning Python for AI development.")

    updated_content = file_path.read_text(encoding="utf-8")

    print("\nUpdated content:\n", updated_content)


# --------------------------------------------------
# Assignment 2: Pathlib
# --------------------------------------------------

def pathlib_operations():
    print("\n--- Assignment 2: Pathlib ---")

    documents_dir = DATA_DIR / "documents"
    documents_dir.mkdir(parents=True, exist_ok=True)

    file_path = documents_dir / "report.txt"

    file_path.write_text(
        "This is a report about Python file handling.",
        encoding="utf-8"
    )

    print("File exists:", file_path.exists())
    print("Is file:", file_path.is_file())
    print("Filename:", file_path.name)
    print("Extension:", file_path.suffix)
    print("Parent directory:", file_path.parent)
    print("Content:", file_path.read_text(encoding="utf-8"))


# --------------------------------------------------
# Assignment 3: JSON Processing
# --------------------------------------------------

def json_processing():
    print("\n--- Assignment 3: JSON Processing ---")

    document = {
        "document_id": 101,
        "filename": "AI_Introduction.pdf",
        "chunks": 5,
        "metadata": {
            "author": "Akshat",
            "category": "AI Engineering"
        }
    }

    # Python dictionary -> JSON string
    json_string = json.dumps(document, indent=4)

    print("JSON string:\n", json_string)
    print("Type:", type(json_string))

    # JSON string -> Python dictionary
    restored_document = json.loads(json_string)

    print("\nRestored dictionary:", restored_document)
    print("Type:", type(restored_document))

    # Save JSON to file
    json_path = DATA_DIR / "document.json"

    with json_path.open("w", encoding="utf-8") as file:
        json.dump(document, file, indent=4)

    # Read JSON from file
    with json_path.open("r", encoding="utf-8") as file:
        loaded_document = json.load(file)

    print("\nAuthor:", loaded_document["metadata"]["author"])


# --------------------------------------------------
# Assignment 4: CSV Processing
# --------------------------------------------------

def csv_processing():
    print("\n--- Assignment 4: CSV Processing ---")

    csv_path = DATA_DIR / "employees.csv"

    employees = [
        {"name": "Akshat", "marks": 85, "subject": "Python"},
        {"name": "Rahul", "marks": 78, "subject": "Python"},
        {"name": "Priya", "marks": 92, "subject": "Python"},
        {"name": "Aman", "marks": 65, "subject": "Python"}
    ]

    fieldnames = ["name", "marks", "subject"]

    # Write original employee data
    with csv_path.open(
        "w", newline="", encoding="utf-8"
    ) as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(employees)

    # Read CSV using DictReader
    with csv_path.open(
        "r", newline="", encoding="utf-8"
    ) as file:
        reader = csv.DictReader(file)
        employee_data = list(reader)

    for employee in employee_data:
        print(
            employee["name"],
            employee["marks"]
        )

    # Calculate average marks
    total_marks = sum(
        int(employee["marks"]) for employee in employee_data
    )

    average_marks = total_marks / len(employee_data)

    # Find highest scorer
    highest_scorer = max(
        employee_data,
        key=lambda employee: int(employee["marks"])
    )

    print("\nAverage marks:", average_marks)
    print(
        "Highest scorer:",
        highest_scorer["name"],
        highest_scorer["marks"]
    )

    # Write results to a new CSV
    results_path = DATA_DIR / "results.csv"

    results = [
        {"metric": "Average Marks", "value": average_marks},
        {
            "metric": "Highest Scorer",
            "value": highest_scorer["name"]
        },
        {
            "metric": "Highest Marks",
            "value": highest_scorer["marks"]
        }
    ]

    with results_path.open(
        "w", newline="", encoding="utf-8"
    ) as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["metric", "value"]
        )
        writer.writeheader()
        writer.writerows(results)

    print("Results saved to:", results_path)


# --------------------------------------------------
# Assignment 5: Pickle
# --------------------------------------------------

def pickle_processing():
    print("\n--- Assignment 5: Pickle ---")

    user = {
        "name": "Akshat",
        "skills": ["Python", "Java", "AI Engineering"],
        "learning_status": True
    }

    pickle_path = DATA_DIR / "user.pkl"

    # Serialize Python object
    with pickle_path.open("wb") as file:
        pickle.dump(user, file)

    # Deserialize Python object
    with pickle_path.open("rb") as file:
        restored_user = pickle.load(file)

    print("Original object:", user)
    print("Restored object:", restored_user)

    print("Objects have equal values:", user == restored_user)


# --------------------------------------------------
# Assignment 6: Mini AI Document Processor
# --------------------------------------------------

def process_document(file_path):
    try:
        content = file_path.read_text(encoding="utf-8")

        # Normalize whitespace and lowercase
        cleaned_text = " ".join(content.split()).lower()

        word_count = len(cleaned_text.split())
        character_count = len(cleaned_text)

        metadata = {
            "filename": file_path.name,
            "word_count": word_count,
            "character_count": character_count,
            "processed": True
        }

        metadata_path = DATA_DIR / "metadata.json"

        with metadata_path.open("w", encoding="utf-8") as file:
            json.dump(metadata, file, indent=4)

        print("\n--- Assignment 6: AI Document Processor ---")
        print("Cleaned text:", cleaned_text)
        print("Word count:", word_count)
        print("Character count:", character_count)
        print("Metadata:", metadata)

        return metadata

    except FileNotFoundError:
        print("Document not found:", file_path)

    except PermissionError:
        print("Permission denied:", file_path)

    except OSError as error:
        print("File processing error:", error)

    return None


# --------------------------------------------------
# Assignment 7: JSON Exception Handling
# --------------------------------------------------

def read_json_safely(file_path):
    try:
        with file_path.open("r", encoding="utf-8") as file:
            data = json.load(file)

        print("JSON loaded successfully:", data)
        return data

    except FileNotFoundError:
        print("Error: JSON file does not exist.")

    except json.JSONDecodeError:
        print("Error: Invalid JSON format.")

    except PermissionError:
        print("Error: Permission denied.")

    except OSError as error:
        print("File operation error:", error)

    return None


def exception_handling():
    print("\n--- Assignment 7: Exception Handling ---")

    # Valid JSON
    valid_path = DATA_DIR / "document.json"
    read_json_safely(valid_path)

    # Missing JSON file
    missing_path = DATA_DIR / "missing.json"
    read_json_safely(missing_path)

    # Invalid JSON
    invalid_path = DATA_DIR / "invalid.json"
    invalid_path.write_text(
        '{"name": "Akshat", "age": }',
        encoding="utf-8"
    )

    read_json_safely(invalid_path)


# --------------------------------------------------
# Main Function
# --------------------------------------------------

def main():
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    text_file_processing()
    pathlib_operations()
    json_processing()
    csv_processing()
    pickle_processing()

    sample_path = DATA_DIR / "sample.txt"
    process_document(sample_path)

    exception_handling()


if __name__ == "__main__":
    main()
