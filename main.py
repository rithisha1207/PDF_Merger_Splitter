
import os
from pypdf import PdfReader, PdfWriter

def merge_pdfs():
    files = input("Enter PDF filenames separated by commas: ").split(",")
    writer = PdfWriter()

    for filename in files:
        filename = filename.strip()

        if os.path.exists(filename) and filename.lower().endswith(".pdf"):
            reader = PdfReader(filename)
            for page in reader.pages:
                writer.add_page(page)
        else:
            print("File not found:", filename)
            return

    with open("merged.pdf", "wb") as file:
        writer.write(file)

    print("PDF files merged successfully!")

def split_pdf():
    filename = input("Enter PDF filename: ")

    if not os.path.exists(filename):
        print("PDF file not found!")
        return

    reader = PdfReader(filename)
    os.makedirs("output", exist_ok=True)

    for i, page in enumerate(reader.pages):
        writer = PdfWriter()
        writer.add_page(page)

        with open(f"output/page_{i + 1}.pdf", "wb") as file:
            writer.write(file)

    print("PDF split successfully! Check the output folder.")

while True:
    print("\n===== PDF MERGER & SPLITTER =====")
    print("1. Merge PDFs")
    print("2. Split PDF")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        merge_pdfs()
    elif choice == "2":
        split_pdf()
    elif choice == "3":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")
