from agent.compliance_agent import check_compliance
import fitz  # PyMuPDF
import os

# PDF file path
pdf_path = os.path.join("data", "assignment.pdf")

# Open PDF
document = fitz.open(pdf_path)

# Read all pages
text = ""
for page in document:
    text += page.get_text()

# Print extracted text
print(text)

# Save extracted text
with open("data/extracted_text.txt", "w", encoding="utf-8") as file:
    file.write(text)

print("✅ PDF text extracted successfully!")

result = check_compliance(text)

print("\nCompliance Report:")
print(result)