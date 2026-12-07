from copy import deepcopy
import json
import unittest
from unittest.mock import patch

from classify_papers import Model, validate_proposal
from deduplicate import matches
from fetch_papers import parse_arxiv, parse_crossref
from library import PAPERS, read_json
from parse_papers import candidate, group_records
from update_database import apply_decisions, fingerprint


class MetadataTests(unittest.TestCase):
    def test_parse_arxiv_and_crossref_linked_versions(self):
        atom = b"""<feed xmlns="http://www.w3.org/2005/Atom" xmlns:arxiv="http://arxiv.org/schemas/atom">
        <entry><id>http://arxiv.org/abs/2601.12345v2</id><title>Example Driving World Model</title>
        <author><name>A Reader</name></author><published>2026-01-12T00:00:00Z</published>
        <summary>We forecast occupancy for autonomous driving. https://github.com/group/model.</summary>
        <arxiv:doi>10.1234/DRIVE</arxiv:doi></entry></feed>"""
        work = {"message": {"items": [{
            "title": ["Example Driving World Model"], "DOI": "10.1234/drive",
            "published": {"date-parts":[[2026,6]]}, "author":[{"given":"A","family":"Reader"}],
            "abstract":"<jats:p>We forecast occupancy.</jats:p>", "container-title":["Test Proceedings"],
            "relation":{"has-preprint":[{"id":"10.48550/arXiv.2601.12345"}]},
        }]}}
        preprint, publication = parse_arxiv(atom)[0], parse_crossref(json.dumps(work))[0]
        self.assertEqual(preprint["resource_candidates"], ["https://github.com/group/model"])
        self.assertEqual(publication["arxiv_id"], "2601.12345")
        grouped = group_records([preprint, publication])
        self.assertEqual(len(grouped), 1)
        draft = candidate(grouped[0], [])
        self.assertEqual(draft["status"], "pending")
        self.assertEqual(draft["paper"]["venue"], "Test Proceedings")
        self.assertIn("autonomous driving", draft["abstract"])
        self.assertEqual(len(draft["source_records"]), 2)
        self.assertEqual(draft["resource_candidates"]["github_repositories"], ["https://github.com/group/model"])
        self.assertIsNone(draft["paper"]["links"]["code"])


class ReviewTests(unittest.TestCase):
    def setUp(self):
        self.existing = read_json(PAPERS)[0]

    def test_pending_and_rejected_papers_cannot_publish(self):
        result = apply_decisions([self.existing], [{"status":"pending"}, {"status":"reject"}], "2026-12-07")
        self.assertEqual(result, [self.existing])

    def test_approval_is_idempotent_and_requires_a_reviewer(self):
        entry = {"status":"approve", "paper":self.existing}
        with self.assertRaises(ValueError):
            apply_decisions([], [entry], "2026-12-07")
        entry["reviewed_by"] = "maintainer"
        first = apply_decisions([], [entry], "2026-12-07")
        self.assertEqual(first, [self.existing])
        self.assertEqual(first, apply_decisions(first, [entry], "2026-12-07"))

    def test_existing_metadata_requires_a_fresh_update(self):
        changed = deepcopy(self.existing)
        changed["summary_zh"] += "这是维护者修订。"
        decision = {"status":"update", "reviewed_by":"maintainer", "paper":changed}
        with self.assertRaisesRegex(ValueError, "expected_sha256"):
            apply_decisions([self.existing], [decision], "2026-12-07")
        decision["expected_sha256"] = fingerprint(self.existing)
        self.assertEqual(apply_decisions([self.existing], [decision], "2026-12-07"), [changed])

    def test_aliased_arxiv_version_matches_existing_paper(self):
        original = {"id":"original", "title":"Different title", "arxiv_aliases":["2504.04348"]}
        preprint = {"id":"candidate", "title":"Alias", "arxiv_id":"2504.04348v3"}
        self.assertEqual(list(matches(preprint, [original])), [
            {"id":"original", "reason":"arxiv_id", "exact":True},
        ])

    def test_distinct_record_cannot_duplicate_title_or_identifier(self):
        duplicate = {**self.existing, "id":"another-record"}
        entry = {"status":"approve", "reviewed_by":"maintainer", "paper":duplicate}
        with self.assertRaisesRegex(ValueError, "duplicate of"):
            apply_decisions([self.existing], [entry], "2026-12-07")


class ModelTests(unittest.TestCase):
    def test_model_uses_abstract_and_canonical_vocabulary(self):
        proposal = {"relevance":"relevant", "category":"world-model", "tags":["Occupancy"],
                    "summary_zh":"该方法预测未来占据以评估候选轨迹。",
                    "reason_zh":"与驾驶预测直接相关。", "evidence_quote":"forecast future occupancy"}
        abstract = "We forecast future occupancy for autonomous vehicles."
        answer = {"choices":[{"message":{"content":json.dumps(proposal)}}]}
        with patch.dict("os.environ", {"OPENAI_API_KEY":"test-key", "PAPER_MODEL":"test-model",
                                       "PAPER_MODEL_BASE_URL":"https://example.test/v1"}):
            with patch("classify_papers.http_read", return_value=json.dumps(answer).encode()) as send:
                output = Model().propose("A paper", abstract,
                    [{"id":"world-model", "description":"Driving world models."}], ["Occupancy"])
        self.assertEqual(output, proposal)
        sent = json.loads(send.call_args.kwargs["body"])
        self.assertEqual(json.loads(sent["messages"][1]["content"])["abstract"], abstract)
        with self.assertRaisesRegex(ValueError, "does not match"):
            validate_proposal(proposal, "Unrelated paper.", {"world-model"}, {"Occupancy"})


if __name__ == "__main__":
    unittest.main()

