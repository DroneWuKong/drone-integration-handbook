"""Focused topic pages must preserve publication holds and legacy links."""

import tempfile
import unittest
from pathlib import Path

from handbook_builder.site import ContentEntry, _published_topics, _topic_document, _write_topic_pages


def entry(number, state="published", markup=None):
    return ContentEntry(
        relative_path=f"fundamentals/chapter-{number}.md",
        source_path=Path(f"fundamentals/chapter-{number}.md"),
        anchor=f"ch{number}",
        title="Example chapter",
        kind="chapter",
        group="RF",
        order=number,
        number=number,
        html=markup or '<h1>Example chapter</h1><p><a href="#ch2">Next chapter</a></p>',
        publication_state=state,
    )


class TopicPageTests(unittest.TestCase):
    def test_holds_never_get_focused_pages(self):
        topics = _published_topics([entry(1, "hold"), entry(3)])
        self.assertEqual([item[1] for item in topics], ["drone-antennas"])

    def test_focused_page_has_own_canonical_and_complete_handbook_links(self):
        document = _topic_document(entry(1), "uas-radio-links", "UAS Radio Links", "Link types.", "test-release")
        self.assertIn('href="https://uas-handbook.com/topics/uas-radio-links/"', document)
        self.assertIn('<base href="/">', document)
        self.assertIn('href="/#ch1"', document)
        self.assertIn('href="#ch2"', document)
        self.assertNotIn("analytics/ingest", document)

    def test_evidence_flags_link_to_working_full_handbook_action(self):
        flagged = entry(1, markup='<button type="button" class="report-claim" data-report-claim="sample">Flag this</button>')
        document = _topic_document(flagged, "uas-radio-links", "UAS Radio Links", "Link types.", "test-release")
        self.assertIn('href="/#ch1">Flag this in full Handbook</a>', document)
        self.assertNotIn('class="report-claim"', document)

    def test_generated_page_is_absent_for_hold(self):
        with tempfile.TemporaryDirectory() as directory:
            paths = _write_topic_pages(Path(directory), [entry(1, "hold"), entry(3)], "test-release")
            self.assertEqual(paths, ["topics/drone-antennas/"])
            self.assertTrue((Path(directory) / "topics/drone-antennas/index.html").is_file())
            self.assertFalse((Path(directory) / "topics/uas-radio-links/index.html").exists())


if __name__ == "__main__":
    unittest.main()
