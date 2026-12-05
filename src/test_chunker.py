from src.text_chunker import split_text_into_chunks
text = "Deadlock is a problem in operating systems. " * 30
chunks = split_text_into_chunks(text)
print("Total chunks:", len(chunks))
for i, chunk in enumerate(chunks):
    print("\nChunk", i + 1)
    print(chunk)