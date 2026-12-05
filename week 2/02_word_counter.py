# Word Counter using Text File

def count_text_file():

    filename = input("Enter the text file name (example: sample.txt): ").strip()

    try:
        with open(filename, "r", encoding="utf-8") as file:
            content = file.read()

        # Calculate statistics
        words = content.split()
        lines = content.splitlines()
        characters = len(content)

        # Display results
        print("\n========== WORD COUNTER ==========")
        print("File Name          :", filename)
        print("Total Words        :", len(words))
        print("Total Lines        :", len(lines))
        print("Total Characters  :", characters)
        print("==================================")

    except FileNotFoundError:
        print("\nError: File not found!")
        print("Please check the file name and try again.")

    except PermissionError:
        print("\nError: Permission denied while reading the file.")


# Main Program
print("========== TEXT FILE WORD COUNTER ==========")
count_text_file()