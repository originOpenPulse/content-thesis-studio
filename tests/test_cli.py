import tempfile
import unittest
from pathlib import Path

from content_thesis_studio.cli import doctor, validate_config, write_feedback


def repo_root() -> Path:
    return Path(__file__).resolve().parents[1]


class CliTests(unittest.TestCase):
    def test_validate_config_passes(self) -> None:
        self.assertEqual(validate_config(repo_root()), [])

    def test_doctor_passes(self) -> None:
        self.assertEqual(doctor(repo_root()), [])

    def test_write_feedback(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            output = write_feedback(
                Path(directory),
                topic="Real Estate Rebound",
                views="12000",
                completion="38%",
                comments="240",
            )
            text = output.read_text(encoding="utf-8")
            self.assertIn("Real Estate Rebound", text)
            self.assertIn("12000", text)
            self.assertIn("38%", text)
            self.assertIn("240", text)


if __name__ == "__main__":
    unittest.main()
