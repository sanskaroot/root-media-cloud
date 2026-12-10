import importlib.util
import tempfile
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).with_name("issue_video_request.py")
spec = importlib.util.spec_from_file_location("issue_video_request", MODULE_PATH)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def valid_event():
    return {
        "action": "labeled",
        "sender": {"login": "sanskaroot"},
        "label": {"name": "make-video"},
        "issue": {
            "user": {"login": "sanskaroot"},
            "state": "open",
            "body": "Please make a short video.\nTopic: Panchatantra friendship",
            "labels": [{"name": "make-video"}],
        },
    }


class IssueVideoRequestTests(unittest.TestCase):
    def test_valid_owner_issue(self):
        self.assertEqual(module.validate_issue_event(valid_event(), "sanskaroot"), "Panchatantra friendship")

    def test_accepts_hindi_topic(self):
        self.assertEqual(module.validate_topic("पंचतंत्र की कहानी"), "पंचतंत्र की कहानी")

    def test_rejects_non_owner_labeler(self):
        event = valid_event()
        event["sender"]["login"] = "someone-else"
        with self.assertRaises(ValueError):
            module.validate_issue_event(event, "sanskaroot")

    def test_rejects_non_owner_issue_author(self):
        event = valid_event()
        event["issue"]["user"]["login"] = "someone-else"
        with self.assertRaises(ValueError):
            module.validate_issue_event(event, "sanskaroot")


    def test_rejects_other_label_event(self):
        event = valid_event()
        event["label"]["name"] = "help wanted"
        with self.assertRaises(ValueError):
            module.validate_issue_event(event, "sanskaroot")


    def test_rejects_duplicate_video_attempt(self):
        event = valid_event()
        event["issue"]["labels"].append({"name": "video-attempted"})
        with self.assertRaises(ValueError):
            module.validate_issue_event(event, "sanskaroot")

    def test_rejects_missing_label(self):
        event = valid_event()
        event["issue"]["labels"] = []
        with self.assertRaises(ValueError):
            module.validate_issue_event(event, "sanskaroot")


    def test_rejects_closed_issue(self):
        event = valid_event()
        event["issue"]["state"] = "closed"
        with self.assertRaises(ValueError):
            module.validate_issue_event(event, "sanskaroot")

    def test_rejects_pull_request(self):
        event = valid_event()
        event["issue"]["pull_request"] = {"url": "https://example.invalid"}
        with self.assertRaises(ValueError):
            module.validate_issue_event(event, "sanskaroot")

    def test_rejects_wrong_action(self):
        event = valid_event()
        event["action"] = "opened"
        with self.assertRaises(ValueError):
            module.validate_issue_event(event, "sanskaroot")

    def test_rejects_missing_topic(self):
        event = valid_event()
        event["issue"]["body"] = "No topic"
        with self.assertRaises(ValueError):
            module.validate_issue_event(event, "sanskaroot")

    def test_rejects_multiple_topic_lines(self):
        event = valid_event()
        event["issue"]["body"] += "\nTopic: second topic"
        with self.assertRaises(ValueError):
            module.validate_issue_event(event, "sanskaroot")

    def test_rejects_instruction_markup_and_shell_characters(self):
        for topic in ("topic; rm -rf /", "topic <script>", "a\nb"):
            with self.subTest(topic=topic), self.assertRaises(ValueError):
                module.validate_topic(topic)

    def test_rejects_overlong_topic(self):
        with self.assertRaises(ValueError):
            module.validate_topic("a" * 101)

    def test_prepare_replaces_one_placeholder(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "task.md"
            path.write_text("Topic: {{VIDEO_TOPIC}}\n", encoding="utf-8")
            module.prepare_task_file(path, "Panchatantra friendship")
            self.assertEqual(path.read_text(encoding="utf-8"), "Topic: Panchatantra friendship\n")

    def test_prepare_rejects_missing_placeholder(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "task.md"
            path.write_text("No placeholder", encoding="utf-8")
            with self.assertRaises(ValueError):
                module.prepare_task_file(path, "Panchatantra friendship")


if __name__ == "__main__":
    unittest.main()
