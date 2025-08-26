def file_read_write():
    # Ask user for a filename
    filename = input("Enter the filename to read: ")

    try:
        # Attempt to read the file
        with open(filename, 'r') as file:
            content = file.read()

        # Modify content (example: convert to uppercase)
        modified_content = content.upper()

        # Create a new file name
        new_filename = f"modified_{filename}"

        # Write modified content to new file
        with open(new_filename, 'w') as new_file:
            new_file.write(modified_content)

        print(f"File successfully read and modified version saved as '{new_filename}'")

    except FileNotFoundError:
        print("Error: The file does not exist. Please check the filename and try again.")

    except PermissionError:
        print("Error: Permission denied. Cannot read the file.")

    except Exception as e:
        # Catch any other unforeseen errors
        print(f"An unexpected error occurred: {e}")
        
file_read_write()
