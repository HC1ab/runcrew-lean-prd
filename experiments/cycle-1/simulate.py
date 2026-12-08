"""E1 (H2) 가상 데이터 시뮬레이션 — 실제 사용자 데이터가 아님.

실행: python experiments/cycle-1/simulate.py   (결과: matches.csv, results.json 덮어씀)

입력
- personas.csv: LLM(Claude)이 만든 신청자 페르소나 24명. 성향 두 개를 1~5로 가짐
    stranger_anxiety: 낯선 사람을 1:1로 만나는 데 대한 불안
    commitment:       약속을 지키는 꾸준함
- survey.csv: LLM이 만든 문제 설문 응답자 32명 (신청과 분리된 집단)

행동 모델 (가정 — 이 숫자들이 결과를 정한다. 근거 데이터 없음)
- 매칭: 같은 동네 + 같은 시간대에서 페이스 구간을 정렬해 인접한 두 명을 묶음. 페이스 차이가 1구간을 넘으면 묶지 않음
- 수락 확률  = 0.95 - 0.08 * (stranger_anxiety - 1)
- 출석 확률  = 0.40 + 0.12 * (commitment - 1) - 0.06 * (stranger_anxiety - 1) - 0.05(겨울)   [0.05, 0.98]로 자름
- 성사: 두 명 모두 수락하고 두 명 모두 출석한 쌍
- 난수: random.Random(SEED). 매칭 순서대로 a 수락, b 수락, a 출석, b 출석 순으로 뽑는다
"""
from __future__ import annotations

import csv
import json
import random
from pathlib import Path

SEED = 20261208
WINTER_PENALTY = 0.05
HERE = Path(__file__).parent


def clamp(x: float, lo: float, hi: float) -> float:
    return max(lo, min(hi, x))


def p_accept(r: dict) -> float:
    return clamp(0.95 - 0.08 * (int(r["stranger_anxiety"]) - 1), 0.0, 1.0)


def p_show(r: dict) -> float:
    a, c = int(r["stranger_anxiety"]), int(r["commitment"])
    return clamp(0.40 + 0.12 * (c - 1) - 0.06 * (a - 1) - WINTER_PENALTY, 0.05, 0.98)


def make_pairs(people: list[dict]) -> tuple[list[tuple[dict, dict]], list[dict]]:
    groups: dict[tuple[str, str], list[dict]] = {}
    for p in people:
        groups.setdefault((p["area"], p["time_slot"]), []).append(p)
    pairs, unmatched = [], []
    for key in sorted(groups):
        queue = sorted(groups[key], key=lambda p: (int(p["pace_band"]), p["id"]))
        while len(queue) >= 2:
            a, b = queue[0], queue[1]
            if abs(int(a["pace_band"]) - int(b["pace_band"])) <= 1:
                pairs.append((a, b))
                queue = queue[2:]
            else:
                unmatched.append(queue.pop(0))
        unmatched.extend(queue)
    return pairs, unmatched


def main() -> dict:
    people = list(csv.DictReader(open(HERE / "personas.csv", encoding="utf-8")))
    survey = list(csv.DictReader(open(HERE / "survey.csv", encoding="utf-8")))
    rng = random.Random(SEED)

    pairs, unmatched = make_pairs(people)
    rows = []
    for i, (a, b) in enumerate(pairs, start=1):
        a_acc, b_acc = rng.random() < p_accept(a), rng.random() < p_accept(b)
        a_in = a_acc and rng.random() < p_show(a)
        b_in = b_acc and rng.random() < p_show(b)
        rows.append({
            "match_id": f"E1-{i:02d}", "runner_a": a["id"], "runner_b": b["id"],
            "area": a["area"], "time_slot": a["time_slot"],
            "a_accepted": a_acc, "b_accepted": b_acc, "a_checked_in": a_in, "b_checked_in": b_in,
            "both_accepted": a_acc and b_acc, "both_checked_in": a_in and b_in,
        })

    accepted_pairs = [r for r in rows if r["both_accepted"]]
    success_pairs = [r for r in accepted_pairs if r["both_checked_in"]]
    accepted_people = sum(r["a_accepted"] + r["b_accepted"] for r in rows)
    showed_people = sum(r["a_checked_in"] + r["b_checked_in"] for r in rows)
    m1_yes = sum(s["alone_skipped_last_month"] == "예" for s in survey)

    # 자체 검사: 성사 쌍은 수락 쌍의 부분집합이어야 한다
    assert len(success_pairs) <= len(accepted_pairs) <= len(rows)

    result = {
        "data": "VIRTUAL (LLM personas + seeded behavior model) — not real users",
        "seed": SEED,
        "signups": len(people),
        "pairs_proposed": len(rows),
        "unmatched": [p["id"] for p in unmatched],
        "pairs_both_accepted": len(accepted_pairs),
        "pairs_both_checked_in": len(success_pairs),
        "M2_pair_success_rate": round(len(success_pairs) / len(accepted_pairs), 4) if accepted_pairs else None,
        "person_show_rate_for_comparison": round(showed_people / accepted_people, 4) if accepted_people else None,
        "survey_respondents": len(survey),
        "M1_problem_agreement": round(m1_yes / len(survey), 4),
    }

    with open(HERE / "matches.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    (HERE / "results.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return result


if __name__ == "__main__":
    print(json.dumps(main(), ensure_ascii=False, indent=2))
