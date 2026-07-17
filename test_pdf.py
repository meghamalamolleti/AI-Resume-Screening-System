from utils.pdf_reader import extract_pdf_text

pdf_path = "resumes/resume_megha.pdf.pdf"

text = extract_pdf_text(pdf_path)
print(text)