def read_and_modify_file():
    try:
        # Ask user for the filename
        input_file = input("Enter the name of the file to read: ")
        
        # Open and read the original file
        with open(input_file, 'r') as file:
            content = file.read()
        
        # Modify the content (Example: Convert to uppercase)
        modified_content = content.upper()
        
        # Write the modified content to a new file
        output_file = "modified_" + input_file
        with open(output_file, 'w') as new_file:
            new_file.write(modified_content)
        
        print(f"✅ Modified content has been written to '{output_file}'")

    except FileNotFoundError:
        print("❌ Error: The file you specified does not exist.")
    except PermissionError:
        print("❌ Error: You do not have permission to read this file.")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}")

# Run the function
read_and_modify_file()