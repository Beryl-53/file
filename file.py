# file_read_write.py

def main():
    filename = input("Enter the filename to read: ")
    try:
        with open(filename, 'r') as infile:
            content = infile.read()
    except FileNotFoundError:
        print("Error: File not found.")
        return
    except IOError:
        print("Error: Cannot read the file.")
        return

    # Modify the content (example: convert to uppercase)
    modified_content = content.upper()

    new_filename = f"modified_{filename}"
    try:
        with open(new_filename, 'w') as outfile:
            outfile.write(modified_content)
        print(f"Modified content written to {new_filename}")
    except IOError:
        print("Error: Cannot write to the new file.")

if __name__ == "__main__":
    main()
