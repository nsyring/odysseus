"""extract_youtube_id should handle /shorts/ and /live/ URLs (in addition to
/watch, /embed, and youtu.be). These are common YouTube URL formats that
currently return None, so transcript extraction silently fails for them.
"""
from src.youtube_handler import extract_youtube_id


def test_extract_id_from_shorts_url():
    assert extract_youtube_id("https://www.youtube.com/shorts/abc123XYZ_") == "abc123XYZ_"


def test_extract_id_from_live_url():
    assert extract_youtube_id("https://www.youtube.com/live/Live4242Id-") == "Live4242Id-"


def test_shorts_url_with_query_params():
    assert extract_youtube_id("https://youtube.com/shorts/abc123XYZ_?si=foo") == "abc123XYZ_"


def test_existing_watch_and_embed_still_work():
    assert extract_youtube_id("https://www.youtube.com/watch?v=dQw4w9WgXcQ") == "dQw4w9WgXcQ"
    assert extract_youtube_id("https://www.youtube.com/embed/dQw4w9WgXcQ") == "dQw4w9WgXcQ"
