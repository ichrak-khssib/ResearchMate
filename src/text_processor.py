
def split_text_into_chunks(pages):

    chunk_size = 1000
    chunk_overlap = 200

    chunks = []

    for page in pages:

        page_number = page["page"]
        text = page["text"]

        start = 0

        while start < len(text):

            end = start + chunk_size

            chunk_text = text[start:end]

            if chunk_text.strip():

                chunks.append({
                    "chunk_id": len(chunks) + 1,
                    "page": page_number,
                    "text": chunk_text
                })

            start += chunk_size - chunk_overlap

    return chunks
