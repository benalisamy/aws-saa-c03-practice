# scripts/build_zero_bias_exam_bank.py
# Compiles a zero-bias, 260-question AWS SAA-C03 exam bank (4 sets x 65 questions)
# directly from modular per-variant catalogs in catalog_domain1..4.py and multichoice_catalog.py.

import os
import sys
import json
import random
import re

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from catalog_domain1 import domain1_topics
from catalog_domain2 import domain2_topics
from catalog_domain3 import domain3_topics
from catalog_domain4 import domain4_topics
from multichoice_catalog import MULTICHOICE_TOPICS

# Preserve exact stable IDs across the 4 sets so existing user sessions / bookmarks remain compatible.
PRESERVED_ID_MAP = {
    ("set-1", "concept-mc-42"): "set1-01", ("set-1", "concept-sc-40"): "set1-02", ("set-1", "concept-sc-13"): "set1-03",
    ("set-1", "concept-sc-23"): "set1-04", ("set-1", "concept-mc-55"): "set1-05", ("set-1", "concept-sc-18"): "set1-06",
    ("set-1", "concept-sc-22"): "set1-07", ("set-1", "concept-sc-01"): "set1-08", ("set-1", "concept-mc-21"): "set1-09",
    ("set-1", "concept-sc-56"): "set1-10", ("set-1", "concept-sc-06"): "set1-11", ("set-1", "concept-sc-48"): "set1-12",
    ("set-1", "concept-sc-53"): "set1-13", ("set-1", "concept-sc-07"): "set1-14", ("set-1", "concept-sc-62"): "set1-15",
    ("set-1", "concept-sc-64"): "set1-16", ("set-1", "concept-sc-45"): "set1-17", ("set-1", "concept-sc-44"): "set1-18",
    ("set-1", "concept-sc-24"): "set1-19", ("set-1", "concept-mc-34"): "set1-20", ("set-1", "concept-sc-16"): "set1-21",
    ("set-1", "concept-sc-51"): "set1-22", ("set-1", "concept-mc-50"): "set1-23", ("set-1", "concept-sc-65"): "set1-24",
    ("set-1", "concept-sc-46"): "set1-25", ("set-1", "concept-sc-29"): "set1-26", ("set-1", "concept-sc-17"): "set1-27",
    ("set-1", "concept-sc-49"): "set1-28", ("set-1", "concept-sc-27"): "set1-29", ("set-1", "concept-sc-38"): "set1-30",
    ("set-1", "concept-sc-57"): "set1-31", ("set-1", "concept-sc-35"): "set1-32", ("set-1", "concept-sc-04"): "set1-33",
    ("set-1", "concept-sc-61"): "set1-34", ("set-1", "concept-sc-28"): "set1-35", ("set-1", "concept-sc-41"): "set1-36",
    ("set-1", "concept-sc-60"): "set1-37", ("set-1", "concept-sc-20"): "set1-38", ("set-1", "concept-mc-02"): "set1-39",
    ("set-1", "concept-sc-05"): "set1-40", ("set-1", "concept-mc-36"): "set1-41", ("set-1", "concept-sc-31"): "set1-42",
    ("set-1", "concept-sc-19"): "set1-43", ("set-1", "concept-sc-47"): "set1-44", ("set-1", "concept-sc-15"): "set1-45",
    ("set-1", "concept-sc-32"): "set1-46", ("set-1", "concept-sc-33"): "set1-47", ("set-1", "concept-sc-59"): "set1-48",
    ("set-1", "concept-sc-10"): "set1-49", ("set-1", "concept-sc-11"): "set1-50", ("set-1", "concept-sc-63"): "set1-51",
    ("set-1", "concept-sc-52"): "set1-52", ("set-1", "concept-sc-12"): "set1-53", ("set-1", "concept-sc-25"): "set1-54",
    ("set-1", "concept-sc-08"): "set1-55", ("set-1", "concept-sc-26"): "set1-56", ("set-1", "concept-mc-14"): "set1-57",
    ("set-1", "concept-sc-58"): "set1-58", ("set-1", "concept-sc-09"): "set1-59", ("set-1", "concept-sc-03"): "set1-60",
    ("set-1", "concept-sc-54"): "set1-61", ("set-1", "concept-sc-30"): "set1-62", ("set-1", "concept-sc-39"): "set1-63",
    ("set-1", "concept-sc-43"): "set1-64", ("set-1", "concept-sc-37"): "set1-65",

    ("set-2", "concept-sc-25"): "set2-01", ("set-2", "concept-mc-55"): "set2-02", ("set-2", "concept-sc-51"): "set2-03",
    ("set-2", "concept-sc-32"): "set2-04", ("set-2", "concept-sc-29"): "set2-05", ("set-2", "concept-sc-41"): "set2-06",
    ("set-2", "concept-sc-64"): "set2-07", ("set-2", "concept-sc-12"): "set2-08", ("set-2", "concept-sc-30"): "set2-09",
    ("set-2", "concept-sc-20"): "set2-10", ("set-2", "concept-sc-38"): "set2-11", ("set-2", "concept-sc-57"): "set2-12",
    ("set-2", "concept-sc-46"): "set2-13", ("set-2", "concept-sc-49"): "set2-14", ("set-2", "concept-mc-36"): "set2-15",
    ("set-2", "concept-sc-40"): "set2-16", ("set-2", "concept-sc-03"): "set2-17", ("set-2", "concept-sc-65"): "set2-18",
    ("set-2", "concept-sc-33"): "set2-19", ("set-2", "concept-sc-01"): "set2-20", ("set-2", "concept-sc-06"): "set2-21",
    ("set-2", "concept-sc-59"): "set2-22", ("set-2", "concept-sc-43"): "set2-23", ("set-2", "concept-sc-07"): "set2-24",
    ("set-2", "concept-sc-35"): "set2-25", ("set-2", "concept-sc-08"): "set2-26", ("set-2", "concept-mc-21"): "set2-27",
    ("set-2", "concept-sc-37"): "set2-28", ("set-2", "concept-sc-44"): "set2-29", ("set-2", "concept-sc-52"): "set2-30",
    ("set-2", "concept-sc-53"): "set2-31", ("set-2", "concept-sc-62"): "set2-32", ("set-2", "concept-sc-17"): "set2-33",
    ("set-2", "concept-mc-50"): "set2-34", ("set-2", "concept-sc-58"): "set2-35", ("set-2", "concept-sc-48"): "set2-36",
    ("set-2", "concept-mc-42"): "set2-37", ("set-2", "concept-sc-22"): "set2-38", ("set-2", "concept-sc-05"): "set2-39",
    ("set-2", "concept-sc-09"): "set2-40", ("set-2", "concept-sc-23"): "set2-41", ("set-2", "concept-sc-15"): "set2-42",
    ("set-2", "concept-sc-10"): "set2-43", ("set-2", "concept-mc-34"): "set2-44", ("set-2", "concept-sc-56"): "set2-45",
    ("set-2", "concept-sc-47"): "set2-46", ("set-2", "concept-sc-11"): "set2-47", ("set-2", "concept-sc-24"): "set2-48",
    ("set-2", "concept-sc-13"): "set2-49", ("set-2", "concept-sc-18"): "set2-50", ("set-2", "concept-sc-04"): "set2-51",
    ("set-2", "concept-sc-26"): "set2-52", ("set-2", "concept-sc-39"): "set2-53", ("set-2", "concept-sc-45"): "set2-54",
    ("set-2", "concept-sc-31"): "set2-55", ("set-2", "concept-sc-19"): "set2-56", ("set-2", "concept-sc-27"): "set2-57",
    ("set-2", "concept-mc-14"): "set2-58", ("set-2", "concept-sc-54"): "set2-59", ("set-2", "concept-sc-28"): "set2-60",
    ("set-2", "concept-mc-02"): "set2-61", ("set-2", "concept-sc-60"): "set2-62", ("set-2", "concept-sc-16"): "set2-63",
    ("set-2", "concept-sc-63"): "set2-64", ("set-2", "concept-sc-61"): "set2-65",

    ("set-3", "concept-sc-37"): "set3-01", ("set-3", "concept-sc-24"): "set3-02", ("set-3", "concept-sc-31"): "set3-03",
    ("set-3", "concept-sc-41"): "set3-04", ("set-3", "concept-sc-52"): "set3-05", ("set-3", "concept-sc-17"): "set3-06",
    ("set-3", "concept-sc-62"): "set3-07", ("set-3", "concept-sc-15"): "set3-08", ("set-3", "concept-sc-07"): "set3-09",
    ("set-3", "concept-sc-10"): "set3-10", ("set-3", "concept-sc-51"): "set3-11", ("set-3", "concept-sc-46"): "set3-12",
    ("set-3", "concept-mc-36"): "set3-13", ("set-3", "concept-mc-21"): "set3-14", ("set-3", "concept-sc-03"): "set3-15",
    ("set-3", "concept-sc-59"): "set3-16", ("set-3", "concept-sc-33"): "set3-17", ("set-3", "concept-sc-01"): "set3-18",
    ("set-3", "concept-sc-26"): "set3-19", ("set-3", "concept-sc-16"): "set3-20", ("set-3", "concept-mc-02"): "set3-21",
    ("set-3", "concept-sc-22"): "set3-22", ("set-3", "concept-sc-05"): "set3-23", ("set-3", "concept-sc-06"): "set3-24",
    ("set-3", "concept-sc-12"): "set3-25", ("set-3", "concept-sc-19"): "set3-26", ("set-3", "concept-mc-34"): "set3-27",
    ("set-3", "concept-sc-61"): "set3-28", ("set-3", "concept-sc-20"): "set3-29", ("set-3", "concept-sc-65"): "set3-30",
    ("set-3", "concept-sc-63"): "set3-31", ("set-3", "concept-sc-54"): "set3-32", ("set-3", "concept-sc-45"): "set3-33",
    ("set-3", "concept-sc-08"): "set3-34", ("set-3", "concept-sc-28"): "set3-35", ("set-3", "concept-sc-43"): "set3-36",
    ("set-3", "concept-sc-25"): "set3-37", ("set-3", "concept-mc-55"): "set3-38", ("set-3", "concept-sc-35"): "set3-39",
    ("set-3", "concept-sc-47"): "set3-40", ("set-3", "concept-sc-38"): "set3-41", ("set-3", "concept-sc-09"): "set3-42",
    ("set-3", "concept-sc-44"): "set3-43", ("set-3", "concept-sc-58"): "set3-44", ("set-3", "concept-sc-57"): "set3-45",
    ("set-3", "concept-mc-42"): "set3-46", ("set-3", "concept-sc-40"): "set3-47", ("set-3", "concept-sc-11"): "set3-48",
    ("set-3", "concept-sc-13"): "set3-49", ("set-3", "concept-sc-64"): "set3-50", ("set-3", "concept-sc-30"): "set3-51",
    ("set-3", "concept-sc-29"): "set3-52", ("set-3", "concept-sc-56"): "set3-53", ("set-3", "concept-sc-18"): "set3-54",
    ("set-3", "concept-sc-32"): "set3-55", ("set-3", "concept-sc-60"): "set3-56", ("set-3", "concept-sc-53"): "set3-57",
    ("set-3", "concept-mc-14"): "set3-58", ("set-3", "concept-sc-23"): "set3-59", ("set-3", "concept-sc-48"): "set3-60",
    ("set-3", "concept-mc-50"): "set3-61", ("set-3", "concept-sc-04"): "set3-62", ("set-3", "concept-sc-49"): "set3-63",
    ("set-3", "concept-sc-27"): "set3-64", ("set-3", "concept-sc-39"): "set3-65",

    ("set-4", "concept-mc-55"): "set4-01", ("set-4", "concept-sc-61"): "set4-02", ("set-4", "concept-sc-54"): "set4-03",
    ("set-4", "concept-sc-31"): "set4-04", ("set-4", "concept-sc-28"): "set4-05", ("set-4", "concept-sc-51"): "set4-06",
    ("set-4", "concept-sc-39"): "set4-07", ("set-4", "concept-sc-33"): "set4-08", ("set-4", "concept-sc-26"): "set4-09",
    ("set-4", "concept-mc-02"): "set4-10", ("set-4", "concept-mc-34"): "set4-11", ("set-4", "concept-sc-16"): "set4-12",
    ("set-4", "concept-sc-24"): "set4-13", ("set-4", "concept-sc-45"): "set4-14", ("set-4", "concept-sc-56"): "set4-15",
    ("set-4", "concept-sc-15"): "set4-16", ("set-4", "concept-mc-14"): "set4-17", ("set-4", "concept-sc-08"): "set4-18",
    ("set-4", "concept-sc-35"): "set4-19", ("set-4", "concept-sc-23"): "set4-20", ("set-4", "concept-sc-62"): "set4-21",
    ("set-4", "concept-sc-19"): "set4-22", ("set-4", "concept-sc-52"): "set4-23", ("set-4", "concept-sc-65"): "set4-24",
    ("set-4", "concept-sc-49"): "set4-25", ("set-4", "concept-sc-60"): "set4-26", ("set-4", "concept-sc-32"): "set4-27",
    ("set-4", "concept-sc-38"): "set4-28", ("set-4", "concept-sc-17"): "set4-29", ("set-4", "concept-sc-47"): "set4-30",
    ("set-4", "concept-sc-25"): "set4-31", ("set-4", "concept-sc-01"): "set4-32", ("set-4", "concept-sc-09"): "set4-33",
    ("set-4", "concept-mc-21"): "set4-34", ("set-4", "concept-sc-29"): "set4-35", ("set-4", "concept-sc-06"): "set4-36",
    ("set-4", "concept-sc-13"): "set4-37", ("set-4", "concept-mc-36"): "set4-38", ("set-4", "concept-sc-53"): "set4-39",
    ("set-4", "concept-sc-04"): "set4-40", ("set-4", "concept-sc-46"): "set4-41", ("set-4", "concept-sc-11"): "set4-42",
    ("set-4", "concept-sc-22"): "set4-43", ("set-4", "concept-sc-48"): "set4-44", ("set-4", "concept-sc-27"): "set4-45",
    ("set-4", "concept-sc-41"): "set4-46", ("set-4", "concept-sc-18"): "set4-47", ("set-4", "concept-sc-58"): "set4-48",
    ("set-4", "concept-sc-44"): "set4-49", ("set-4", "concept-sc-57"): "set4-50", ("set-4", "concept-sc-07"): "set4-51",
    ("set-4", "concept-sc-05"): "set4-52", ("set-4", "concept-sc-10"): "set4-53", ("set-4", "concept-mc-42"): "set4-54",
    ("set-4", "concept-sc-40"): "set4-55", ("set-4", "concept-sc-37"): "set4-56", ("set-4", "concept-sc-63"): "set4-57",
    ("set-4", "concept-sc-20"): "set4-58", ("set-4", "concept-sc-12"): "set4-59", ("set-4", "concept-sc-43"): "set4-60",
    ("set-4", "concept-sc-64"): "set4-61", ("set-4", "concept-mc-50"): "set4-62", ("set-4", "concept-sc-03"): "set4-63",
    ("set-4", "concept-sc-30"): "set4-64", ("set-4", "concept-sc-59"): "set4-65",
}

MC_META = {
    2: {
        "domain": "Domain 1: Design Secure Architectures",
        "services": ["Amazon S3", "S3 Versioning", "MFA Delete"],
    },
    14: {
        "domain": "Domain 1: Design Secure Architectures",
        "services": ["AWS WAF", "AWS Shield", "Amazon CloudFront"],
    },
    21: {
        "domain": "Domain 2: Design Resilient Architectures",
        "services": ["Amazon SQS", "Amazon CloudWatch", "Application Decoupling"],
    },
    34: {
        "domain": "Domain 2: Design Resilient Architectures",
        "services": ["Amazon RDS", "Read Replicas", "High Availability"],
    },
    36: {
        "domain": "Domain 2: Design Resilient Architectures",
        "services": ["AWS Direct Connect", "AWS Site-to-Site VPN", "AWS Transit Gateway"],
    },
    42: {
        "domain": "Domain 3: Design High-Performing Architectures",
        "services": ["AWS Lambda", "Amazon VPC", "Networking"],
    },
    50: {
        "domain": "Domain 3: Design High-Performing Architectures",
        "services": ["Amazon Kinesis", "Streaming Data", "Analytics"],
    },
    55: {
        "domain": "Domain 4: Design Cost-Optimized Architectures",
        "services": ["Amazon VPC", "Amazon S3", "Amazon DynamoDB", "Gateway VPC Endpoints"],
    },
}


def clean_option_text(text: str) -> str:
    t = re.sub(r"\s{2,}", " ", text.strip())
    if t and not t.endswith("."):
        t += "."
    return t


def max_letter_streak(seq) -> int:
    if not seq:
        return 0
    best = 1
    curr = 1
    for i in range(1, len(seq)):
        if seq[i] == seq[i - 1]:
            curr += 1
            if curr > best:
                best = curr
        else:
            curr = 1
    return best


def assign_sc_positions(count_by_set_idx: int, ordered_sc_indices: list, s_idx: int) -> dict:
    """Assign exactly {15,14,14,14} balanced slots to ordered SC indices with max streak <= 3."""
    counts = [14, 14, 14, 14]
    counts[s_idx % 4] += 1  # Totals across 4 sets: exactly 57 A, 57 B, 57 C, 57 D
    base_pool = [0] * counts[0] + [1] * counts[1] + [2] * counts[2] + [3] * counts[3]
    if len(base_pool) != len(ordered_sc_indices):
        raise ValueError(f"Expected {len(base_pool)} SC questions, got {len(ordered_sc_indices)}")

    for attempt in range(500):
        candidate = list(base_pool)
        rng = random.Random(7777 + s_idx * 97 + attempt)
        rng.shuffle(candidate)
        if max_letter_streak(candidate) <= 3:
            return {q_key: pos for q_key, pos in zip(ordered_sc_indices, candidate)}

    raise RuntimeError(f"Could not find streak <= 3 assignment for set index {s_idx}")


def compile_zero_bias_bank():
    sc_topics = domain1_topics + domain2_topics + domain3_topics + domain4_topics
    mc_topic_ids = [2, 14, 21, 34, 36, 42, 50, 55]

    if len(sc_topics) != 57:
        raise ValueError(f"Expected 57 SC topics, got {len(sc_topics)}")
    if set(MULTICHOICE_TOPICS.keys()) != set(mc_topic_ids):
        raise ValueError(f"MC catalog keys mismatch: {sorted(MULTICHOICE_TOPICS.keys())} vs {mc_topic_ids}")

    # Spread across ALL 10 possible 2-choice pairs (A/B through D/E) cleanly across the 4 sets
    mc_pairs_by_set = [
        [(0, 1), (0, 2), (1, 3), (2, 4), (0, 4), (1, 4), (2, 3), (3, 4)],  # Set 1
        [(0, 3), (1, 2), (2, 4), (0, 4), (1, 3), (0, 1), (1, 4), (2, 3)],  # Set 2
        [(3, 4), (0, 2), (1, 4), (0, 3), (1, 2), (2, 3), (0, 1), (0, 4)],  # Set 3
        [(1, 3), (2, 3), (3, 4), (1, 2), (0, 3), (2, 4), (0, 2), (1, 4)],  # Set 4
    ]

    letters = ["A", "B", "C", "D", "E"]
    sets_data = ["set-1", "set-2", "set-3", "set-4"]

    sc_by_id = {t["id"]: t for t in sc_topics}
    if len(sc_by_id) != 57:
        raise ValueError("Duplicate topic IDs detected in SC catalogs")

    all_generated_questions = []

    for s_idx, set_name in enumerate(sets_data):
        # Collect ordered SC items matching PRESERVED_ID_MAP order for this set so streak check runs on live quiz order
        set_concepts_in_order = [
            (cid, qid)
            for (es, cid), qid in sorted(PRESERVED_ID_MAP.items(), key=lambda kv: kv[1])
            if es == set_name
        ]
        if len(set_concepts_in_order) != 65:
            raise ValueError(f"Set {set_name} expected 65 questions in PRESERVED_ID_MAP, got {len(set_concepts_in_order)}")

        ordered_sc_cids = [cid for cid, _ in set_concepts_in_order if cid.startswith("concept-sc-")]
        ordered_mc_cids = [cid for cid, _ in set_concepts_in_order if cid.startswith("concept-mc-")]

        sc_pos_map = assign_sc_positions(len(ordered_sc_cids), ordered_sc_cids, s_idx)
        mc_pair_map = {
            f"concept-mc-{mc_id:02d}": mc_pairs_by_set[s_idx][idx]
            for idx, mc_id in enumerate(mc_topic_ids)
        }

        for q_seq_idx, (concept_id, q_id) in enumerate(set_concepts_in_order):
            if concept_id.startswith("concept-sc-"):
                t_id = int(concept_id.split("-")[-1])
                topic = sc_by_id[t_id]
                variant = next((v for v in topic["variants"] if v["examSet"] == set_name), None)
                if not variant:
                    raise ValueError(f"Missing {set_name} variant for SC topic {t_id}")

                target_pos = sc_pos_map[concept_id]
                corr_text = clean_option_text(variant["correct"])

                distractors = [
                    (clean_option_text(d_txt), d_rsn.strip())
                    for d_txt, d_rsn in variant["distractors"]
                ]
                if len(distractors) != 3:
                    raise ValueError(f"{q_id}: expected 3 distractors, got {len(distractors)}")

                rng_slot = random.Random(13000 + s_idx * 100 + q_seq_idx)
                rng_slot.shuffle(distractors)

                slots = [None] * 4
                slots[target_pos] = (corr_text, True, "")
                other_slots = [p for p in range(4) if p != target_pos]
                for p, (d_txt, d_rsn) in zip(other_slots, distractors):
                    slots[p] = (d_txt, False, d_rsn)

                formatted_options = []
                incorrect_reasons = {}
                corr_letter = letters[target_pos]

                for p in range(4):
                    let = letters[p]
                    txt, is_corr, rsn = slots[p]
                    formatted_options.append({"id": let, "text": txt})
                    if not is_corr:
                        incorrect_reasons[let] = rsn

                all_generated_questions.append({
                    "id": q_id,
                    "conceptId": concept_id,
                    "examSet": set_name,
                    "title": variant["title"],
                    "domain": topic["domain"],
                    "services": topic["services"],
                    "isMultipleChoice": False,
                    "scenario": re.sub(r"\s{2,}", " ", variant["scenario"].strip()),
                    "question": variant["question"].strip(),
                    "options": formatted_options,
                    "correctAnswers": [corr_letter],
                    "explanation": {
                        "summary": variant["summary"].strip(),
                        "correctReason": f"Option {corr_letter} is correct: " + variant["why"].strip(),
                        "incorrectReasons": incorrect_reasons,
                        "awsDocLink": variant["doc"].strip(),
                        "cheatSheet": variant["cheat"],
                    },
                })
            else:
                mc_id = int(concept_id.split("-")[-1])
                v = MULTICHOICE_TOPICS[mc_id]["set_variants"][s_idx]
                meta = MC_META[mc_id]
                pair = mc_pair_map[concept_id]

                corr_opts = [(clean_option_text(opt[0]), True, "") for opt in v["options"] if opt[1]]
                dist_opts = [(clean_option_text(opt[0]), False, opt[2].strip()) for opt in v["options"] if not opt[1]]
                if len(corr_opts) != 2 or len(dist_opts) != 3:
                    raise ValueError(f"{q_id}: MC options must be 2 True + 3 False")

                rng_mc = random.Random(21000 + s_idx * 100 + q_seq_idx)
                rng_mc.shuffle(corr_opts)
                rng_mc.shuffle(dist_opts)

                slots = [None] * 5
                slots[pair[0]] = corr_opts[0]
                slots[pair[1]] = corr_opts[1]
                dist_slots = [p for p in range(5) if p not in pair]
                for p, d in zip(dist_slots, dist_opts):
                    slots[p] = d

                formatted_options = []
                incorrect_reasons = {}
                corr_letters = sorted([letters[pair[0]], letters[pair[1]]])

                for p in range(5):
                    let = letters[p]
                    txt, is_corr, rsn = slots[p]
                    formatted_options.append({"id": let, "text": txt})
                    if not is_corr:
                        incorrect_reasons[let] = rsn

                all_generated_questions.append({
                    "id": q_id,
                    "conceptId": concept_id,
                    "examSet": set_name,
                    "title": v["title"],
                    "domain": meta["domain"],
                    "services": meta["services"],
                    "isMultipleChoice": True,
                    "scenario": re.sub(r"\s{2,}", " ", v["scenario"].strip()),
                    "question": v["question"].strip(),
                    "options": formatted_options,
                    "correctAnswers": corr_letters,
                    "explanation": {
                        "summary": v["summary"].strip(),
                        "correctReason": f"Options {corr_letters[0]} and {corr_letters[1]} are correct: " + v["why"].strip(),
                        "incorrectReasons": incorrect_reasons,
                        "awsDocLink": v["doc"].strip(),
                        "cheatSheet": v["cheat"],
                    },
                })

    out_path = os.path.abspath(os.path.join(SCRIPT_DIR, "..", "src", "data", "examQuestions.json"))
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(all_generated_questions, f, indent=2, ensure_ascii=False)

    print(f"Generated {len(all_generated_questions)} questions cleanly -> {out_path}")


if __name__ == "__main__":
    compile_zero_bias_bank()
