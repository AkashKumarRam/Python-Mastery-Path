"""
File Type Check

Take a file name as input (like report.pdf). Check if it ends with
.pdf, .docx, or .txt and print the file type.
"""

file_name = input("Enter Your File name = ")


def check_file_type(file_name):

    if (
        file_name.endswith(".pdf")
        or file_name.endswith(".docx")
        or file_name.endswith(".txt")
    ):
        return f"File is a valid file = {file_name}"
    else:
        return f"Your file is a invalid file = {file_name}"


answer = check_file_type(file_name)
print(answer)
