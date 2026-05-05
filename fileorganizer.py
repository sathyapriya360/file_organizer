import os

path = input("Enter folder path: ")

files = os.listdir(path)

summary = {}  # to store count of each file type

for file in files:
    full_path = os.path.join(path, file)

    # Skip if it's a folder
    if os.path.isdir(full_path):
        continue

    # Split extension
    filename, extension = os.path.splitext(file)

    # Skip files without extension
    if extension == "":
        continue

    extension = extension[1:].lower()  # remove dot and normalize

    folder_path = os.path.join(path, extension)

    # Create folder if not exists
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)

    # Handle duplicate file names
    new_file_path = os.path.join(folder_path, file)
    counter = 1

    while os.path.exists(new_file_path):
        new_name = f"{filename}_{counter}.{extension}"
        new_file_path = os.path.join(folder_path, new_name)
        counter += 1

    # Move file using os.rename
    os.rename(full_path, new_file_path)

    # Update summary
    if extension in summary:
        summary[extension] += 1
    else:
        summary[extension] = 1

# Print summary
print("\n📊 Summary:")
for ext, count in summary.items():
    print(f"Moved {count} {ext.upper()} file(s)")