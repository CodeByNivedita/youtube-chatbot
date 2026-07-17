from langchain_text_splitters import RecursiveCharacterTextSplitter


class TranscriptChunker:

    def __init__(
        self,
        chunk_size: int = 1000,
        chunk_overlap: int = 200,
    ):

        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            separators=["\n\n", "\n", ".", " ", ""],
        )

    def chunk_transcript(self, transcript: list[dict]) -> list[dict]:
        """
        Split transcript into semantic chunks while preserving timestamps.
        """

        chunks = []

        current_text = ""
        current_start = None
        current_end = None

        for item in transcript:

            line = item["text"] + " "

            if current_start is None:
                current_start = item["start"]

            # If adding this line exceeds the chunk size,
            # split the accumulated text using LangChain.
            if len(current_text) + len(line) > self.splitter._chunk_size:

                split_chunks = self.splitter.split_text(current_text)

                for chunk in split_chunks:
                    chunks.append(
                        {
                            "text": chunk,
                            "start": round(current_start, 2),
                            "end": round(current_end, 2),
                        }
                    )

                current_text = line
                current_start = item["start"]

            else:
                current_text += line

            current_end = item["start"] + item["duration"]

        if current_text:

            split_chunks = self.splitter.split_text(current_text)

            for chunk in split_chunks:
                chunks.append(
                    {
                        "text": chunk,
                        "start": round(current_start, 2),
                        "end": round(current_end, 2),
                    }
                )

        return chunks