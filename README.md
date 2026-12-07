# Python Practice

This repository contains Python lecture examples and practice exercises, followed by introductory MongoDB and PyMongo examples. Use the files to review each topic and experiment with the code.

## Python topics

| File(s) | Topics |
| --- | --- |
| `pythonLec1.py` | Input and output, variables, data types, and operators |
| `pythonLec2.py` | Strings and conditional statements |
| `pythonLec3.py` | Lists and tuples |
| `pythonLec4.py` | Dictionaries and sets |
| `pythonLec5.py` | Loops |
| `pythonLec6.py` | Functions and recursion |
| `pythonLec7.py` | File input/output |
| `pythonLec8.py`, `pythonLec9.py` | Object-oriented programming |
| `practice.py` | General Python practice exercises and examples, including a student record system |

### File input/output modes

- `r`: read (default)
- `w`: write, replacing existing file contents
- `x`: create a new file and open it for writing
- `a`: append to a file, creating it if needed
- `b`: binary mode
- `t`: text mode (default)
- `+`: allow both reading and writing

### Object-oriented programming

- **Class:** a blueprint for creating objects
- **Object:** an instance of a class
- **Abstraction:** expose essential features while hiding implementation details
- **Encapsulation:** group data and related methods together
- **Inheritance:** derive a class from another class
- **Polymorphism:** use a common interface for different types or behaviors

## MongoDB

MongoDB is a NoSQL document database. Databases contain collections, and collections contain documents. Core topics in these examples include CRUD operations (create, read, update, and delete), filtering documents with queries, and indexes for improving query performance.

## PyMongo examples

PyMongo is the Python driver for connecting to and working with MongoDB.

- `main.py`: verifies the MongoDB connection and reads records from `ecommerce.sales`.
- `1_Create_db_collection.py`: connects to the local MongoDB server, drops the `store` database, and inserts sample books into the `books` collection.
- `2_Read.py`: reads books and demonstrates filtering by title, author, year range, and projection.
- `3_Update.py`: demonstrates single and multiple document updates, adding an array value, and assigning sequential `record_id` values.
- `4_Delete.py`: demonstrates deleting one matching book and deleting books by year.

> **Note:** Running `1_Create_db_collection.py` deletes the existing `store` database before inserting sample data. Use it only with a local practice database whose contents can be discarded.
