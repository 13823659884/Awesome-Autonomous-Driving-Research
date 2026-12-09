from datetime import date, timedelta
import json
import unittest
from unittest.mock import patch

from auto_update import plan_update, primary_for
from catalog_topic import contextual_tags
from library import DATA, PAPERS, read_json, taxonomy
from render_readme import README, CARD, block, paper_markdown, sync_readme
from rule_screen import RuleScreen
from source_adapters import from_catalog, parse_openalex, parse_openreview, parse_semantic, raw_record

TODAY = "2026-12-07"
ABSTRACT = ("Autonomous driving models need to forecast how road scenes change. "
            "We introduce an occupancy world model for autonomous driving to predict future occupancy. "
            "The approach represents static roads and moving vehicles in the same spatial grid. "
            "The experiments evaluate occupancy forecasting in several real driving datasets.")


def fixture(abstract=ABSTRACT):
    url = "https://arxiv.org/abs/2612.99999"
    return raw_record("arXiv", url, url, "Example Research on Autonomous Driving Occupancy Dynamics", ["Alex Kim"],
                      TODAY, abstract, arxiv="2612.99999", venue="arXiv", primary=True, preprint=True)


class ScreeningTests(unittest.TestCase):
    def test_abstract_mentions_driving_only_as_example(self):
        abstract = ("Video world models can support interactive environments (e.g., autonomous driving or robotics). "
                    "We propose a world model to predict future video frames with explicit action conditioning. "
                    "We evaluate the approach on Rocket Science and ViZDoom with game-specific physics metrics.")
        result = RuleScreen().assess(abstract, {"world-model", "driving-paradigms"})
        self.assertEqual(result["status"], "driving_context_uncertain")

    def test_title_is_insufficient(self):
        row = fixture("")
        with patch("auto_update.primary_for") as fetch:
            added, queue, counts, errors = plan_update(
                [], [], {"records": [row]}, taxonomy(), ["Occupancy"], TODAY, model_limit=0, max_add=5)
        self.assertEqual(added, [])
        self.assertEqual(queue[0]["reason"], "insufficient_abstract")
        self.assertEqual(counts["new_pending"], 1)
        fetch.assert_not_called()

    def test_general_vision_and_aerial_benchmarks_stay_in_review(self):
        examples = (
            ("Spatial reasoning is important for applications like autonomous driving and embodied AI. "
             "We introduce a dataset and benchmark for general spatial reasoning from still images. "
             "The tests compare metric perception across indoor and outdoor images."),
            ("We study semantic occupancy in aerial environments with onboard sensors. "
             "Existing occupancy generation methods target autonomous driving. "
             "We introduce a benchmark of aerial occupancy, with 400 flight episodes and several simulated environments."),
        )
        for abstract in examples:
            with self.subTest(abstract=abstract):
                assessment = RuleScreen().assess(abstract, {"datasets-simulation"})
                self.assertEqual(assessment["status"], "driving_context_uncertain")

    def test_use_of_a_dataset_is_not_a_dataset_contribution(self):
        abstract = ("Autonomous driving requires robust trajectory predictions in challenging situations. "
                    "We introduce an end-to-end planning method trained on a driving dataset. "
                    "The approach optimizes trajectories and is evaluated on a public benchmark in closed-loop simulation.")
        self.assertEqual(RuleScreen().assess(abstract, {"datasets-simulation"})["status"],
                         "method_or_contribution_uncertain")
        self.assertEqual(RuleScreen().assess(abstract, {"datasets-simulation", "planning-control"})["category"],
                         "planning-control")

    def test_physics_informed_learning_needs_an_explicit_learned_mechanism(self):
        abstract = ("Variation in vehicle dynamics limits the predictive accuracy of a fixed model. "
                    "We introduce a physics-informed neural network for vehicle dynamics prediction. "
                    "The architecture embeds nonlinear equations of motion within the trainable model. "
                    "We assess the resulting dynamics predictions across multiple road conditions.")
        active = {category["id"] for category in taxonomy()}
        self.assertEqual(RuleScreen().assess(abstract, active)["category"], "physics-informed")
        tag = "Physics-Aware World Models"
        self.assertIn(tag, contextual_tags("Kinematics-Aware World Models for Driving", "", []))
        self.assertNotIn(tag, contextual_tags("Survey of Kinematics-Aware World Models", "", []))

    def test_crossref_primary_checks_doi_and_registered_formal_version(self):
        queried = {"source": "Crossref", "doi": "10.1234/drive"}
        draft = {"title": "A Driving Study"}
        item = {"title": [draft["title"]], "DOI": queried["doi"], "type": "journal-article",
                "container-title": ["Test Journal"], "abstract": ABSTRACT,
                "author": [{"given": "A", "family": "Reader"}], "published": {"date-parts": [[2026, 10]]}}
        with patch("auto_update.http_read", return_value=json.dumps({"message": item}).encode()):
            accepted, reason = primary_for(draft, [queried])
        self.assertIsNone(reason)
        self.assertTrue(accepted["primary"])
        self.assertEqual(accepted["authors"], ["A Reader"])
        item["DOI"] = "10.1234/wrong"
        with patch("auto_update.http_read", return_value=json.dumps({"message": item}).encode()):
            self.assertEqual(primary_for(draft, [queried]), (None, "primary_source_unverified"))

    def test_high_confidence_record_preserves_author_and_never_invents_links(self):
        row = fixture()
        with patch("auto_update.primary_for", return_value=(row, None)):
            added, pending, _, _ = plan_update(
                [], [], {"records": [row]}, taxonomy(), ["Occupancy"], TODAY, model_limit=0, max_add=5)
        self.assertEqual(pending, [])
        self.assertEqual(added[0]["category"], "world-model")
        self.assertEqual(added[0]["authors"], ["Alex Kim"])
        self.assertEqual(added[0]["summary_origin"], "rules")
        self.assertNotIn(ABSTRACT, str(added[0]))
        self.assertIsNone(added[0]["links"]["code"])
        with patch("auto_update.primary_for") as fetch:
            second, _, counts, _ = plan_update(
                added, [], {"records": [row]}, taxonomy(), ["Occupancy"], TODAY, model_limit=0, max_add=5)
        self.assertEqual(second, [])
        self.assertEqual(counts["known_duplicate"], 1)
        fetch.assert_not_called()

    def test_unverified_paper_remains_in_queue(self):
        row = fixture()
        with patch("auto_update.primary_for", return_value=(None, "arxiv_metadata_mismatch")):
            added, queue, _, _ = plan_update(
                [], [], {"records": [row]}, taxonomy(), ["Occupancy"], TODAY, model_limit=0, max_add=5)
        self.assertEqual(added, [])
        self.assertEqual(queue[0]["reason"], "arxiv_metadata_mismatch")

    def test_a_new_official_version_keeps_existing_paper_intact(self):
        row = fixture()
        with patch("auto_update.primary_for", return_value=(row, None)):
            accepted, _, _, _ = plan_update(
                [], [], {"records":[row]}, taxonomy(), ["Occupancy"], TODAY, model_limit=0, max_add=5)
        official = {**row, "source":"CVF", "source_url":"https://openaccess.thecvf.com/content/CVPR2026/example.html",
                    "paper_url":"https://openaccess.thecvf.com/content/CVPR2026/example.html",
                    "venue":"CVPR", "preprint":False}
        with patch("auto_update.primary_for") as fetch:
            added, queue, _, _ = plan_update(
                accepted, [], {"records":[official]}, taxonomy(), ["Occupancy"], TODAY, model_limit=0, max_add=5)
        self.assertEqual(added, [])
        self.assertEqual(queue[0]["reason"], "possible_duplicate_or_related_version")
        self.assertEqual(queue[0]["duplicate_matches"][0]["id"], accepted[0]["id"])
        fetch.assert_not_called()


class ProvidersTests(unittest.TestCase):
    def test_parse_openalex_and_semantic_metadata(self):
        oa = {"results": [{"id":"https://openalex.org/W123","title":"Study","doi":"https://doi.org/10.1234/test",
                           "publication_date":TODAY,"primary_location":{"source":{"display_name":"Proceedings"}},
                           "locations":[{"landing_page_url":"https://arxiv.org/abs/2612.99999"}],
                           "authorships":[{"author":{"display_name":"Alex Kim"}}],
                           "abstract_inverted_index":{"prediction":[1],"Occupancy":[0]}}]}
        ss = {"data":[{"title":"Study","url":"https://www.semanticscholar.org/paper/abc","year":2026,
                       "externalIds":{"DOI":"10.1234/test","ArXiv":"2612.99999"},
                       "authors":[{"name":"Alex Kim"}],"abstract":"Occupancy prediction"}]}
        a, b = next(parse_openalex(oa)), next(parse_semantic(ss))
        self.assertEqual(a["abstract"], b["abstract"])
        self.assertEqual(a["arxiv_id"], b["arxiv_id"])
        self.assertEqual(a["doi"], b["doi"])
        self.assertFalse(a["primary"])

    def test_openreview_submissions_do_not_claim_acceptance(self):
        main = {"id":"paper", "forum":"paper", "cdate":1796601600000, "content":{
            "title":{"value":"A driving study"}, "abstract":{"value":ABSTRACT},
            "authors":{"value":[{"name":"Alex Kim"},{"id":"Missing"}]},"venue":{"value":"Submitted to ICLR"},
            "venueid":{"value":"ICLR.cc/2027/Conference/Submission"}}}
        notes = {"notes":[main, {**main, "id":"review"}, {**main, "id":"archived", "ddate":123}]}
        rows = list(parse_openreview(notes,date(2026,12,1),date(2026,12,10)))
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["authors"], ["Alex Kim"])
        self.assertIsNone(rows[0]["venue"])
        self.assertFalse(rows[0]["primary"])

    def test_pmlr_index_uses_titles_next_to_abs_links(self):
        source = b"""<div class="paper"><p class="title">Driving World Model with Latent Forecasting</p>
        <p class="links"><a href="/v306/kim26.html">abs</a></p></div>
        <div class="paper"><p class="title">An Autonomous Protein Reasoning Tool</p>
        <p class="links"><a href="/v306/lee26.html">abs</a></p></div>"""
        rows = from_catalog(source,"https://proceedings.mlr.press/v306/","PMLR/306",2026)
        self.assertEqual(rows,[("https://proceedings.mlr.press/v306/kim26.html",
                                "Driving World Model with Latent Forecasting")])


class MarkdownTests(unittest.TestCase):
    def test_new_insert_preserves_existing_rows_and_human_text(self):
        papers = read_json(PAPERS)
        known = papers[0]
        note = "See the maintainer's note on related work."
        marker = f'<!-- paper:{known["id"]} -->'
        original = (README.read_text(encoding="utf-8")
                    .replace(marker, marker + " <!-- Hand-edited row -->", 1)
                    .replace("<!-- catalog:end -->", f"{note}\n\n<!-- catalog:end -->", 1))
        latest = date.fromisoformat(max(p["added_at"] for p in papers)) + timedelta(days=1)
        draft = {**known, "id":"synthetic-markdown-test", "title":"A separate research catalog example",
                 "year":date.today().year, "doi":None, "arxiv_id":None, "title_aliases":[],
                 "arxiv_aliases":[], "tags":["Example"], "added_at":latest.isoformat()}
        result = sync_readme(original, papers + [draft], taxonomy())
        before_rows = {m[1]: m[0] for m in CARD.finditer(original)}
        after_rows = {m[1]: m[0] for m in CARD.finditer(result)}
        self.assertEqual(before_rows, {k:v for k,v in after_rows.items() if k in before_rows})
        self.assertIn(note, result)
        self.assertIn("**" + latest.isoformat() + "** · 1 entry added.", result)
        start, end = block(result, "topic-world-model-scene-prediction-and-generation")
        self.assertIn(after_rows[draft["id"]], result[start:end])
        self.assertEqual(result, sync_readme(result, papers + [draft], taxonomy()))

    def test_table_escapes_pipes_and_has_one_badge_per_destination(self):
        sample = read_json(PAPERS)[0]
        official = "https://github.com/example/driving"
        example = {**sample, "id":"test-driving-model", "title":"Example: Driving | Planning",
                   "venue":"CVPR", "year":2026, "links":{**sample["links"], "code":official, "project":official + "/"}}
        layout = read_json(DATA / "readme_layout.json")
        row = paper_markdown(example, layout)
        self.assertIn(r"Driving \| Planning", row)
        self.assertIn("CVPR 2026", row)
        self.assertIn("/github/stars/example/driving?", row)
        self.assertNotIn("![Website]", row)
        description = "用 3.0 版模型联合处理 | 感知。第二句留在论文数据库。"
        blank = paper_markdown({**example, "links":{"paper":sample["links"]["paper"]},
                                "summary_zh":description}, layout)
        self.assertTrue(blank.endswith(r"| — | 用 3.0 版模型联合处理 \| 感知。 |" + "\n"))
        math_title = next(paper for paper in read_json(PAPERS) if paper["id"] == "arxiv-2507-09144")
        self.assertIn("**I²-World**", paper_markdown(math_title, layout))


if __name__ == "__main__":
    unittest.main()

