# Day 12 — File Handling, JSON, CSV, Paths & Serialization

## Overview

This day focuses on reading, writing, managing and processing data using Python.

File handling and serialization are important in AI Engineering because AI applications frequently work with documents, datasets, metadata, configurations and structured API responses.

## Topics Covered

### 1. File Handling

- Opening and closing files.
- Reading and writing files.
- Appending content.
- File modes: `r`, `w`, `a`, `x`, `b`, `t`, `r+`, `w+`.
- Reading using `read()`, `readline()` and `readlines()`.
- Writing using `write()` and `writelines()`.

### 2. Context Managers

- Using `with open()`.
- Automatic resource management.
- Why context managers are preferred over manually closing files.

### 3. Pathlib

- Working with filesystem paths.
- Creating directories.
- Checking file existence.
- Reading and writing files using `Path`.
- Accessing filename, extension and parent directory.

### 4. JSON

- Python dictionaries and JSON objects.
- `json.dumps()` and `json.loads()`.
- `json.dump()` and `json.load()`.
- Reading and writing JSON files.
- JSON serialization and deserialization.

### 5. CSV

- Reading CSV files using `csv.reader()`.
- Reading structured records using `csv.DictReader()`.
- Writing CSV using `csv.writer()`.
- Writing dictionaries using `csv.DictWriter()`.
- Calculating statistics from CSV datasets.

### 6. Pickle

- Python object serialization.
- Saving objects using `pickle.dump()`.
- Restoring objects using `pickle.load()`.
- Binary file modes.
- Security risks of loading untrusted Pickle files.

### 7. Exception Handling

- `FileNotFoundError`
- `PermissionError`
- `json.JSONDecodeError`
- `OSError`
- Handling file-processing failures gracefully.

## Assignments Completed

| Assignment | Description |
|---|---|
| 01 | Text file processing |
| 02 | Filesystem operations using pathlib |
| 03 | JSON serialization and deserialization |
| 04 | CSV reading, writing and data analysis |
| 05 | Pickle serialization |
| 06 | Mini AI document processor |
| 07 | JSON exception handling |

## Important Concepts

### Serialization vs Deserialization

**Serialization:** Converting an in-memory Python object into a format suitable for storage or transmission.

**Deserialization:** Converting the stored representation back into an in-memory object.

### JSON vs Pickle

| Feature | JSON | Pickle |
|---|---|---|
| Format | Text-based | Binary |
| Language interoperability | High | Python-specific |
| Human-readable | Yes | Generally no |
| Python-specific objects | Limited | Supports many Python objects |
| Security | Safer for data exchange | Never load untrusted files |

### Important Python Functions

| Function | Purpose |
|---|---|
| `open()` | Opens a file |
| `Path()` | Creates a filesystem path object |
| `read_text()` | Reads text from a file |
| `write_text()` | Writes text to a file |
| `json.dumps()` | Python object to JSON string |
| `json.loads()` | JSON string to Python object |
| `json.dump()` | Writes JSON to a file |
| `json.load()` | Reads JSON from a file |
| `csv.DictReader()` | Reads CSV rows as dictionaries |
| `csv.DictWriter()` | Writes dictionary records to CSV |
| `pickle.dump()` | Serializes a Python object |
| `pickle.load()` | Deserializes a Python object |

## AI Engineering Applications

These concepts are useful for:

- Reading documents for RAG applications.
- Processing PDF and text document content.
- Storing document metadata.
- Managing AI application configurations.
- Reading machine learning datasets.
- Processing structured API responses.
- Saving and restoring application data.

## Running the Code

From the Day-12 directory:

```bash
python practice.py
```

The program automatically creates the `data` directory and generates the required sample files.

## Key Takeaways

1. Use context managers for safe file handling.
2. Use pathlib for filesystem path management.
3. Use JSON for structured data exchange.
4. Use CSV for tabular datasets.
5. Understand serialization and deserialization.
6. Never deserialize untrusted Pickle files.
7. Handle file-related exceptions gracefully.
8. Organize file-processing logic into reusable functions.

## Day 12 Progress

**Practical solution prepared:** Seven assignments.

**Next:** Day 13 — Exception Handling, Custom Exceptions, Logging and Debugging.