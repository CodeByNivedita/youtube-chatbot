import re
from youtube_transcript_api import YouTubeTranscriptApi


class TranscriptExtractor:

    @staticmethod
    def extract_video_id(url: str) -> str:
        """
        Extract the YouTube video ID from different URL formats.
        """

        patterns = [
            r"(?:v=)([\w-]{11})",
            r"(?:youtu\.be/)([\w-]{11})",
            r"(?:embed/)([\w-]{11})",
            r"(?:shorts/)([\w-]{11})",
        ]

        for pattern in patterns:
            match = re.search(pattern, url)
            if match:
                return match.group(1)

        raise ValueError("Invalid YouTube URL")

    @classmethod
    def get_transcript(cls, url: str):
        """
        Fetch the transcript of a YouTube video.

        Returns:
            list[dict]: Each item contains
            {
                "text": str,
                "start": float,
                "duration": float
            }
        """

        video_id = cls.extract_video_id(url)

        api = YouTubeTranscriptApi()
        fetched_transcript = api.fetch(video_id)

        transcript = [
            {
                "text": item.text,
                "start": item.start,
                "duration": item.duration,
            }
            for item in fetched_transcript
        ]

        return transcript