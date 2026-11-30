from importlib.util import module_from_spec, spec_from_file_location
from io import BytesIO
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch


SCRIPT = Path(__file__).parents[1] / ".claude/skills/youtube-research/scripts/find_outliers.py"
spec = spec_from_file_location("find_outliers", SCRIPT)
research = module_from_spec(spec)
spec.loader.exec_module(research)
VIDEO_ID = "Yt_Ab-12345"


def video(video_id):
    return {"id": video_id, "snippet": {"thumbnails": {"high": {"url": "https://example.invalid/thumbnail"}}}}


class YouTubeAssetPathTests(unittest.TestCase):
    def test_invalid_ids_do_not_request_or_write(self):
        invalid_values = [None, 42, "", "short", "video 12345", "émissions01", "a" * 12, "../etc/pass"]
        for value in invalid_values:
            with self.subTest(value=value), tempfile.TemporaryDirectory() as tmp:
                tmp_path = Path(tmp)
                with patch.object(research, "urlopen") as fetch:
                    self.assertIsNone(research.download_thumbnail(video(value), tmp_path))
                    self.assertIsNone(research.fetch_transcript(value, "fixture", tmp_path))
                fetch.assert_not_called()
                self.assertEqual(list(tmp_path.iterdir()), [])

    def test_valid_assets_can_be_refreshed(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            responses = [
                BytesIO(b"image"),
                BytesIO(b"updated"),
                BytesIO(b'{"segments":[{"text":"test"}]}'),
            ]
            with patch.object(research, "urlopen", side_effect=responses):
                thumb = Path(research.download_thumbnail(video(VIDEO_ID), tmp_path))
                self.assertEqual(thumb.read_bytes(), b"image")
                self.assertEqual(Path(research.download_thumbnail(video(VIDEO_ID), tmp_path)), thumb)
                self.assertEqual(thumb.read_bytes(), b"updated")
                transcript = Path(research.fetch_transcript(VIDEO_ID, "fixture", tmp_path))
                self.assertEqual(transcript.read_text(encoding="utf-8"), "[00:00] test")
            self.assertEqual({p.name for p in tmp_path.iterdir()}, {VIDEO_ID + ".jpg", VIDEO_ID + ".txt"})

    def test_search_filters_malformed_records(self):
        body = b'{"hits":[{"id":"Yt_Ab-12345"},{"id":"short"},null,{}]}'
        with patch.object(research, "urlopen", return_value=BytesIO(body)):
            self.assertEqual(research.search_outliers(["example"], "fixture"), [{"id": VIDEO_ID}])

    def test_existing_symbolic_link_is_skipped(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            target = tmp_path / "existing"
            target.write_bytes(b"existing")
            try:
                (tmp_path / (VIDEO_ID + ".jpg")).symlink_to(target)
            except OSError:
                self.skipTest("Creating a symbolic link is unavailable on this host")
            with patch.object(research, "urlopen") as fetch:
                self.assertIsNone(research.download_thumbnail(video(VIDEO_ID), tmp_path))
            fetch.assert_not_called()
            self.assertEqual(target.read_bytes(), b"existing")

    def test_link_check_precedes_network_access_on_all_platforms(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            with patch.object(Path, "is_symlink", return_value=True), patch.object(research, "urlopen") as fetch:
                self.assertIsNone(research.fetch_transcript(VIDEO_ID, "fixture", tmp_path))
                self.assertIsNone(research.download_thumbnail(video(VIDEO_ID), tmp_path))
            fetch.assert_not_called()


if __name__ == "__main__":
    unittest.main()
