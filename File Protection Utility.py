import base64


# Function to protect (encode) file content
def protect_file(input_file, protected_file):
    try:
        with open(input_file, "rb") as file:
            file_data = file.read()

        encoded_data = base64.b64encode(file_data)

        with open(protected_file, "wb") as file:
            file.write(encoded_data)

        print(f"File protected successfully: {protected_file}")

    except Exception as e:
        print("Error protecting file:", e)


# Function to restore (decode) file content
def restore_file(protected_file, restored_file):
    try:
        with open(protected_file, "rb") as file:
            encoded_data = file.read()

        decoded_data = base64.b64decode(encoded_data)

        with open(restored_file, "wb") as file:
            file.write(decoded_data)

        print(f"File restored successfully: {restored_file}")

    except Exception as e:
        print("Error restoring file:", e)


# Main Program
print("=== File Protection Utility ===")
print("1. Protect File")
print("2. Restore File")

choice = input("Enter your choice (1/2): ")

if choice == "1":
    input_file = input("Enter original file name: ")
    protected_file = input("Enter protected file name: ")

    protect_file(input_file, protected_file)

elif choice == "2":
    protected_file = input("Enter protected file name: ")
    restored_file = input("Enter restored file name: ")

    restore_file(protected_file, restored_file)

else:
    print("Invalid choice.")
