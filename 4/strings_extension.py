stri = input("Enter the filename: ")

allowed_extensions = (".pdf", ".docx", ".txt")

if stri.lower().endswith(allowed_extensions):
    print("Allowed file type")
else:
    print("File type is not allowed")
