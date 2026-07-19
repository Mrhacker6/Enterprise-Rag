from typing import List
import logfire


def chunk_text(text: str, chunk_size: int = 1500) -> List[str]:
    """
    Simple semantic-ish chunker that splits by paragraph.
    Ensures chunks do not exceed the specified size.
    """

    with logfire.span("Text Chunking", text_length=len(text)):

        if not text.strip():
            return []

        paragraphs = text.split("\n\n")

        chunks = []
        current_chunk = ""

        for p in paragraphs:

            # If adding this paragraph keeps the chunk within the limit
            if len(current_chunk) + len(p) < chunk_size:
                current_chunk += p + "\n\n"

            else:
                # Save the current chunk
                if current_chunk.strip():
                    chunks.append(current_chunk.strip())

                # Start a new chunk
                current_chunk = p + "\n\n"

        # Add the final chunk
        if current_chunk.strip():
            chunks.append(current_chunk.strip())

        valid_chunks = [c for c in chunks if c.strip()]

        logfire.info(f"Chunked into {len(valid_chunks)} valid chunks.")

        return valid_chunks