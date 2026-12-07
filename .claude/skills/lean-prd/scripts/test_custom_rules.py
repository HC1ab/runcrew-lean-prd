"""validate_prd.py에 추가한 규칙의 자체 검사. 실행: python -m unittest discover -s .claude/skills/lean-prd/scripts"""
import tempfile
import unittest
from pathlib import Path

import validate_prd as v

META = "| 제품 | 버전 | 최종 수정 | 관련 가설 |\n|---|---|---|---|\n| X | 0.1 | 2026-12-07 | H1 |\n"

GOOD = {
    "05-metrics.md": "## 2. AARRR 지표\n| ID | 단계 | 지표 | 정의 | 기준 | 목표(MVP) | 가설 |\n|---|---|---|---|---|---|---|\n| M1 | Activation | 매칭 수락률 | a/b | — | ≥ 40% | H1 |\n",
    "06-experiment-plan.md": "## 3. 판단 기준\n| 실험 | 지표 | 통과 ≥ | 실패 < | 회색 |\n|---|---|---|---|---|\n| E1 | M1 | 40% | 25% | 재실험 |\n",
    "03-solution-and-mvp.md": "## 4. MVP 성공 기준\n- M1 ≥ 40%\n",
    "09-milestones.md": "## 1. 마일스톤 개요\n| ID | 이름 | 기간 | 가설 | 산출물 | 종료 조건 | No-Go |\n|---|---|---|---|---|---|---|\n| MS0 | a | W1 | H1 | b | M1 ≥ 40% | P1 |\n",
    "08-tech-stack.md": "### 출처\n- https://a.example/pricing (확인 2026-12-07)\n- https://b.example/pricing (확인 2026-12-07)\n- https://c.example/pricing (확인 2026-12-07)\n",
}


def run(rule, files):
    with tempfile.TemporaryDirectory() as d:
        for name, body in files.items():
            Path(d, name).write_text(META + body, encoding="utf-8")
        r = v.Report()
        rule(Path(d), r)
        return r.fails


class TargetsConsistent(unittest.TestCase):
    def test_matching_numbers_pass(self):
        self.assertEqual(run(v.rule_targets_consistent, GOOD), [])

    def test_threshold_mismatch_is_caught(self):
        files = dict(GOOD, **{"06-experiment-plan.md": GOOD["06-experiment-plan.md"].replace("| 40% |", "| 50% |")})
        fails = run(v.rule_targets_consistent, files)
        self.assertTrue(any("06 E1 M1 통과 50 ≠ 05 목표 40" in f for f in fails), fails)

    def test_milestone_mismatch_is_caught(self):
        files = dict(GOOD, **{"09-milestones.md": GOOD["09-milestones.md"].replace("M1 ≥ 40%", "M1 ≥ 30%")})
        self.assertTrue(any("09 M1 ≥ 30" in f for f in run(v.rule_targets_consistent, files)))


class StackSources(unittest.TestCase):
    def test_three_dated_sources_pass(self):
        self.assertEqual(run(v.rule_stack_sources_dated, GOOD), [])

    def test_url_without_date_fails(self):
        files = {"08-tech-stack.md": "- https://a.example/pricing\n- https://b.example\n- https://c.example\n"}
        self.assertEqual(len(run(v.rule_stack_sources_dated, files)), 1)


class AssumptionsLogged(unittest.TestCase):
    def test_tag_without_cycle0_list_fails(self):
        files = {"02-target-customer.md": "첫 10명은 학과 단톡 [가정]\n", "11-bml-log.md": "## Cycle 0 — 초기 가정\n- 없음\n", "00-overview.md": "## 2. 비전과 현재 단계\n- [가정] 1인\n"}
        fails = run(v.rule_assumptions_logged, files)
        self.assertTrue(any("11 Cycle 0" in f for f in fails), fails)

    def test_no_tags_pass(self):
        self.assertEqual(run(v.rule_assumptions_logged, {"02-target-customer.md": "확인된 사실\n"}), [])


if __name__ == "__main__":
    unittest.main()
