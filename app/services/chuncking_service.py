from langchain_text_splitters import RecursiveCharacterTextSplitter
import uuid


def chunk_document(
    pages: list,
    document_id: str,
    chunk_size: int = 800,
    chunk_overlap: int = 120
):

    full_text = ""
    page_ranges = []

    # Step 1: Combine all pages and track positions
    for page in pages:

        content = page["content"].strip()

        if not content:
            continue

        if full_text:
            full_text += "\n\n"

        start = len(full_text)

        full_text += content

        end = len(full_text)

        page_ranges.append({
            "start": start,
            "end": end,
            "page_number": page["page_number"]
        })

    # Step 2: Configure recursive sentence-aware splitter
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        length_function=len,
        separators=[
            "\n\n",
            "\n",
            ". ",
            "? ",
            "! ",
            "; ",
            " ",
            ""
        ],
        keep_separator="end",
        add_start_index=True
    )

    # Step 3: Split the complete document
    documents = splitter.create_documents([full_text])

    all_chunks = []

    # Step 4: Attach page metadata to each chunk
    for index, document in enumerate(documents):

        start = document.metadata["start_index"]
        end = start + len(document.page_content)

        source_pages = [
            page["page_number"]
            for page in page_ranges
            if start < page["end"] and end > page["start"]
        ]

        all_chunks.append({
            "chunk_id": str(uuid.uuid4()),
            "document_id": document_id,
            "chunk_index": index,
            "page_numbers": source_pages,
            "content": document.page_content
        })

    return all_chunks





    
