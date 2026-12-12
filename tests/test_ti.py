from pathlib import Path
from types import SimpleNamespace
import yaml
from src.utils import build_session_plan, plan_attempt, summarize_training_block, summarize_trials


def test_schedule():
    for p in Path("config").glob("*.yaml"):
        cfg = yaml.safe_load(p.read_text(encoding="utf8"))
        t = cfg["task"]
        blocks = build_session_plan(SimpleNamespace(**t))
        assert sum(len(b["trials"]) for b in blocks) == t["total_trials"]
        assert {r["pair_id"] for r in blocks[-1]["trials"]} == {"AB","BC","CD","DE","AE","BD"}
        assert "{chain_symbols}" not in cfg["stimuli"]["instruction_text"]["text"]
        assert plan_attempt(blocks[0]["trials"], 1) != plan_attempt(blocks[0]["trials"], 2)


def test_every_pair_required():
    rows = [dict(pair_kind="premise",pair_id=p,response_correct=i!=4,timed_out=i==4)
            for p in ("AB","BC","CD","DE") for i in range(5)]
    assert summarize_training_block(rows)["criterion_met"]
    assert not summarize_training_block(rows[:-5])["criterion_met"]
    rows[0]["response_correct"] = False
    assert not summarize_training_block(rows)["criterion_met"]
    assert summarize_trials(rows)["timeout_count"] == 4
