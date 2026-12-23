import hashlib
import json
import sys
import tempfile
import unittest
import urllib.error
from datetime import date
from pathlib import Path
from unittest.mock import patch
from handbook_builder.evidence import load_evidence,decorate_and_inventory
from handbook_builder.site import discover_entries
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from check_sources import inspect,merge_tasks,task_id
ROOT=Path(__file__).resolve().parents[1]
class EvidenceTests(unittest.TestCase):
    def test_monitor_errors_keep_prior_success_but_not_stale_http_codes(self):
        source={"id":"test","url":"https://example.test","accessed":"2026-10-07","review_days":30}
        old={"digest":"old","last_success":"2026-10-30","http_status":403}
        def forbidden(_):raise urllib.error.HTTPError(source["url"],403,"forbidden",{},None)
        _,result,tasks=inspect(source,old,date(2026,11,25),forbidden)
        self.assertEqual((result["digest"],result["last_success"],result["http_status"]),("old","2026-10-30",403))
        def timeout(_):raise TimeoutError()
        _,result,_=inspect(source,result,date(2026,11,26),timeout)
        self.assertNotIn("http_status",result)
        self.assertEqual(result["error"],"TimeoutError")
        _,result,_=inspect(source,result,date(2026,11,27),lambda _:"new")
        self.assertEqual(result["last_success"],"2026-11-27")
        self.assertNotIn("error",result)
        self.assertNotIn("http_status",result)
        self.assertIn("verification-due",{t["reason"] for t in tasks})

    def test_frozen_profile_urls_do_not_follow_directory_order(self):
        current={e.relative_path:(e.identity,e.anchor) for e in discover_entries(ROOT)}
        original=Path.iterdir
        def reverse(path):return iter(reversed(list(original(path))))
        with patch.object(Path,"iterdir",reverse):
            reordered={e.relative_path:(e.identity,e.anchor) for e in discover_entries(ROOT)}
        self.assertEqual(current,reordered)
        self.assertEqual(len(current),165)
    def test_missing_and_duplicate_sources_fail_closed(self):
        data=json.loads((ROOT/"data/evidence.json").read_text())
        with tempfile.TemporaryDirectory() as td:
            root=Path(td);(root/"data").mkdir()
            data["claims"][0]["sources"]=["does-not-exist"]
            (root/"data/evidence.json").write_text(json.dumps(data))
            with self.assertRaises(ValueError):load_evidence(root)
    def test_held_text_has_no_data_records(self):
        entry=discover_entries(ROOT)[0];entry.html='<aside class="notice publication-hold urgent">Hidden specs 999 W</aside><table><tr><th>Power</th></tr><tr><td>999 W</td></tr></table>'
        _,records,tables,state=decorate_and_inventory(entry,{}, {})
        self.assertEqual((records,tables,state),([],[],"hold"))
    def test_monitor_change_failure_and_due_tasks_are_deduplicable(self):
        source={"id":"test","url":"https://example.test","accessed":"2020-01-01","review_days":365}
        a=inspect(source,{"digest":"old"},date(2026,10,1),lambda u:"new")
        b=inspect(source,{"digest":"old"},date(2026,10,1),lambda u:"new")
        self.assertEqual([t["id"] for t in a[2]],[t["id"] for t in b[2]])
        self.assertEqual({t["reason"] for t in a[2]},{"source-content-changed","verification-due"})
        def unavailable(url):raise OSError("network")
        result=inspect(source,{"digest":"old"},date(2026,10,1),unavailable)
        self.assertEqual(result[1]["digest"],"old")
        self.assertIn("source-unavailable",{t["reason"] for t in result[2]})

    def test_monitor_compacts_duplicate_open_tasks_without_erasing_history(self):
        old={
            "legacy-a":{"id":"legacy-a","source_id":"test","reason":"source-content-changed","observed":"2026-09-01","state":"needs-review"},
            "legacy-b":{"id":"legacy-b","source_id":"test","reason":"source-content-changed","observed":"2026-09-02","state":"needs-review"}}
        incoming=[{"id":task_id("test","source-content-changed"),"source_id":"test","reason":"source-content-changed",
            "latest_revision":"new","observed":"2026-10-28","state":"needs-review","scope":"monitor only"}]
        merged=merge_tasks(old,incoming,date(2026,10,28));stable=task_id("test","source-content-changed")
        self.assertEqual(sum(t["state"]=="needs-review" for t in merged.values()),1)
        self.assertEqual(merged[stable]["latest_revision"],"new")
        self.assertEqual(merged[stable]["first_observed"],"2026-09-01")
        self.assertEqual(merged["legacy-a"]["superseded_by"],stable)
        self.assertEqual(merged["legacy-b"]["state"],"superseded")

    def test_monitor_resolves_only_transient_tasks_when_condition_clears(self):
        old={task_id("test",reason):{"id":task_id("test",reason),"source_id":"test","reason":reason,
             "observed":"2026-11-01","state":"needs-review"}
             for reason in ("source-unavailable","verification-due","source-content-changed")}
        other=task_id("other","source-unavailable")
        old[other]={"id":other,"source_id":"other","reason":"source-unavailable",
            "observed":"2026-11-01","state":"needs-review"}
        merged=merge_tasks(old,[],date(2026,12,2),"test")
        self.assertEqual(merged[task_id("test","source-unavailable")]["resolution"],"source-reachable")
        self.assertEqual(merged[task_id("test","verification-due")]["resolution"],"review-date-advanced")
        self.assertEqual(merged[task_id("test","source-content-changed")]["state"],"needs-review")
        self.assertEqual(merged[other]["state"],"needs-review")

    def test_monitor_can_use_explicit_official_monitor_url(self):
        source={"id":"test","url":"https://example.test/landing",
            "monitor_url":"https://docs.example.test/datasheet.pdf",
            "accessed":"2026-12-02","review_days":30}
        seen=[]
        _,result,tasks=inspect(source,{},date(2026,12,2),lambda url:seen.append(url) or "digest")
        self.assertEqual(seen,[source["monitor_url"]])
        self.assertEqual(result["monitored_url"],source["monitor_url"])
        self.assertEqual(tasks,[])
        def unavailable(_):raise TimeoutError()
        _,failed,_=inspect(source,{},date(2026,12,2),unavailable)
        self.assertEqual(failed["monitored_url"],source["monitor_url"])

    def test_stm32n6_uses_official_st_release_notes_monitor_without_advancing_review_date(self):
        data=json.loads((ROOT/"data/evidence.json").read_text())
        source=next(row for row in data["sources"] if row["id"]=="st-stm32n6")
        self.assertEqual(source["url"],
            "https://www.st.com/en/microcontrollers-microprocessors/stm32n6-series.html")
        self.assertEqual(source["monitor_url"],
            "https://raw.githubusercontent.com/STMicroelectronics/stm32n6xx-hal-driver/main/Release_Notes.html")
        self.assertEqual(source["accessed"],"2026-10-07")

    def test_itu_p525_uses_stable_official_pdf_without_advancing_review_date(self):
        data=json.loads((ROOT/"data/evidence.json").read_text())
        source=next(row for row in data["sources"] if row["id"]=="itu-p525")
        self.assertEqual(source["url"],
            "https://www.itu.int/rec/R-REC-P.525-5-202411-I/en")
        self.assertEqual(source["monitor_url"],
            "https://www.itu.int/dms_pubrec/itu-r/rec/p/R-REC-P.525-5-202411-I!!PDF-E.pdf")
        self.assertEqual(source["accessed"],"2026-10-01")

    def test_correction_is_draft_deduplicable_and_preserves_old_version(self):
        from prepare_correction import prepare
        data=json.loads((ROOT/"data/evidence.json").read_text());old=json.dumps(data,sort_keys=True);claim=data["claims"][0]
        proposal=prepare(data,claim["id"],"Updated public wording",claim["sources"],"Explicit scope","Evidence correction","nonsecret-report-id")
        again=prepare(data,claim["id"],"Updated public wording",claim["sources"],"Explicit scope","Evidence correction","nonsecret-report-id")
        self.assertEqual(proposal["id"],again["id"]);self.assertEqual(proposal["before"],claim)
        self.assertIsNone(proposal["proposed"]["verified"]);self.assertEqual(proposal["publication_state"],"draft")
        self.assertNotIn("statement_template",proposal["proposed"]);self.assertEqual(proposal["proposed"]["statement"],"Updated public wording")
        self.assertEqual(json.dumps(data,sort_keys=True),old)

    def test_two_column_specs_are_queryable_without_losing_original_fields(self):
        from handbook_builder.evidence import snapshot
        entry=discover_entries(ROOT)[0]
        entry.html='<table><tr><th>Property</th><th>Value</th></tr><tr><td>Voltage</td><td>5 V</td></tr><tr><td>Voltage</td><td>3.3 V</td></tr></table>'
        rendered,records,tables,state=decorate_and_inventory(entry,{}, {})
        self.assertEqual(records[0]["fields"]["Voltage"],"5 V")
        self.assertEqual(records[0]["fields"]["Property"],"Voltage")
        self.assertEqual(records[0]["status"],"unreviewed")
        self.assertFalse(records[0]["reader_alert"])
        self.assertNotIn("Evidence</th>",rendered)
        self.assertNotIn("material-review-flag",rendered)
        entry.publication_state=state
        exported=snapshot([entry],{},records,tables,"test")
        self.assertEqual(exported["references"][0]["fields"]["Voltage"],["5 V","3.3 V"])

    def test_only_material_unresolved_claims_get_reader_alerts(self):
        entry=discover_entries(ROOT)[0]
        entry.html='<p>Flight time is 25 minutes.</p><p>FAA compliance requires a 10 V safety limit.</p>'
        rendered,records,_,_=decorate_and_inventory(entry,{}, {})
        self.assertEqual(len(records),2)
        self.assertFalse(records[0]["reader_alert"])
        self.assertTrue(records[1]["reader_alert"])
        self.assertEqual(records[1]["reader_alert_priority"],"P0")
        self.assertEqual(rendered.count("material-review-flag"),1)
        self.assertIn("Review needed: regulatory / safety",rendered)
        self.assertNotIn("Evidence not yet reviewed",rendered)

    def test_deployment_commit_is_validated_and_not_invented_locally(self):
        from handbook_builder.site import _source_commit
        with patch.dict("os.environ",{},clear=True):self.assertIsNone(_source_commit())
        with patch.dict("os.environ",{"CF_PAGES_COMMIT_SHA":"a"*40},clear=True):self.assertEqual(_source_commit(),"a"*40)
        with patch.dict("os.environ",{"GITHUB_SHA":"invalid"},clear=True):self.assertIsNone(_source_commit())

    def test_asset_bytes_and_commit_change_release_but_unused_raw_data_does_not(self):
        from test_builder import BuilderTestCase
        from handbook_builder.site import build_site
        fixture=BuilderTestCase();fixture.setUp()
        try:
            root=fixture.root;image=root/"assets/example.svg";image.write_text("<svg>first</svg>")
            build_site(root,root/"site")
            first=json.loads((root/"site/release.json").read_text())["release"]
            (root/"data").mkdir();(root/"data/unused-collection.json").write_text('{"counter":1}')
            build_site(root,root/"site")
            self.assertEqual(first,json.loads((root/"site/release.json").read_text())["release"])
            image.write_text("<svg>second</svg>");build_site(root,root/"site")
            second=json.loads((root/"site/release.json").read_text())["release"];self.assertNotEqual(first,second)
            with patch.dict("os.environ",{"CF_PAGES_COMMIT_SHA":"b"*40},clear=True):build_site(root,root/"site")
            self.assertNotEqual(second,json.loads((root/"site/release.json").read_text())["release"])
            (root/"data/evidence.json").write_text('{"sources":[],"claims":[]}')
            with self.assertRaisesRegex(ValueError,"permanent identity"):discover_entries(root)
        finally:fixture.tearDown()
