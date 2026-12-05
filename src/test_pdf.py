from src.document_processor import extract_text_from_pdf
pdf_path = "data/documents/sample.pdf"
text = extract_text_from_pdf(pdf_path)
print(text)