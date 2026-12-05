# JSON File Reader

import json


def read_json_file():

    filename = input("Enter JSON file name (example: students.json): ").strip()

    try:
        # Open and load JSON data
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)

        # Display formatted JSON data
        print("\n========== JSON FILE CONTENT ==========")
        print(json.dumps(data, indent=4))
        print("=======================================")

        # Display data type
        print("\nData successfully loaded!")
        print("Data Type:", type(data).__name__)

        if isinstance(data, dict):
            print("Total Records:", len(data))

        elif isinstance(data, list):
            print("Total Records:", len(data))

    except FileNotFoundError:
        print("\nError: JSON file not found!")

    except json.JSONDecodeError:
        print("\nError: Invalid JSON format!")

    except PermissionError:
        print("\nError: Permission denied!")


# Main Program
print("========== JSON FILE READER ==========")
read_json_file()