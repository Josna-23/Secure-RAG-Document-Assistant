from src.document_processor import extract_text_from_pdf
from src.text_chunker import split_text_into_chunks
from src.embedding_generator import generate_embeddings
text = extract_text_from_pdf("data/documents/sample.pdf")
chunks = split_text_into_chunks(text)
embeddings = generate_embeddings(chunks)
print("Total chunks:", len(chunks))
print("Embedding shape:", embeddings.shape)
print("First embedding:", embeddings[0])