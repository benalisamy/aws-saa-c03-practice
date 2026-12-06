#!/usr/bin/env python3
"""
scripts/exam_pipeline.py
Industrial CLI & Quality Assurance Gate for AWS SAA-C03 Practice Exam Bank.
Usage:
    python scripts/exam_pipeline.py validate-schema
    python scripts/exam_pipeline.py audit
    python scripts/exam_pipeline.py stats
    python scripts/exam_pipeline.py generate
"""

import sys
import os
import json
import argparse
import subprocess
from collections import Counter

QUESTIONS_FILE = os.path.join(os.path.dirname(__file__), '..', 'src', 'data', 'examQuestions.json')

def load_bank():
    if not os.path.exists(QUESTIONS_FILE):
        print(f"[ERROR] Bank file not found: {QUESTIONS_FILE}", file=sys.stderr)
        sys.exit(1)
    with open(QUESTIONS_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def validate_schema():
    print("=== [1/3] VALIDATING QUESTION BANK SCHEMA ===")
    questions = load_bank()
    print(f"Loaded {len(questions)} questions from {QUESTIONS_FILE}.")

    required_top_fields = ['id', 'examSet', 'title', 'domain', 'services', 'scenario', 'question', 'options', 'correctAnswers', 'explanation']
    required_explanation_fields = ['summary', 'correctReason', 'incorrectReasons', 'awsDocLink', 'cheatSheet']

    errors = []
    valid_letters = {'A', 'B', 'C', 'D', 'E', 'F'}

    for idx, q in enumerate(questions):
        qid = q.get('id', f'index_{idx}')

        for field in required_top_fields:
            if field not in q:
                errors.append(f"{qid}: Missing required field '{field}'")

        options = q.get('options', [])
        if not isinstance(options, list) or len(options) not in (4, 5):
            errors.append(f"{qid}: Expected 4 or 5 options, got {len(options) if isinstance(options, list) else 'non-list'}")

        opt_ids = [opt.get('id') for opt in options if isinstance(opt, dict)]
        if len(set(opt_ids)) != len(options):
            errors.append(f"{qid}: Duplicate option IDs found: {opt_ids}")

        correct = q.get('correctAnswers', [])
        if not isinstance(correct, list) or len(correct) == 0:
            errors.append(f"{qid}: Invalid or empty correctAnswers")
        else:
            for c in correct:
                if c not in opt_ids:
                    errors.append(f"{qid}: Correct answer '{c}' not found in options {opt_ids}")

        expl = q.get('explanation', {})
        if isinstance(expl, dict):
            for ef in required_explanation_fields:
                if ef not in expl:
                    errors.append(f"{qid}: Missing explanation field '{ef}'")

            inc = expl.get('incorrectReasons', {})
            if isinstance(inc, dict):
                distractors = [oid for oid in opt_ids if oid not in correct]
                for d in distractors:
                    if d not in inc or not inc[d]:
                        errors.append(f"{qid}: Missing incorrect reason for distractor '{d}'")

    if errors:
        print(f"\n[FAIL] Found {len(errors)} schema errors:", file=sys.stderr)
        for err in errors[:20]:
            print(f"  - {err}", file=sys.stderr)
        if len(errors) > 20:
            print(f"  ... and {len(errors) - 20} more errors.", file=sys.stderr)
        sys.exit(1)

    print(f"[SUCCESS] All {len(questions)} questions strictly adhere to the SAA-C03 schema.")
    return True

def run_audit():
    print("=== [2/3] RUNNING COMPREHENSIVE BIAS AUDIT ===")
    audit_script = os.path.join(os.path.dirname(__file__), 'run_audit.py')
    res = subprocess.run([sys.executable, audit_script])
    if res.returncode != 0:
        print("[FAIL] Audit script reported failures.", file=sys.stderr)
        sys.exit(res.returncode)

    print("\n=== [3/3] RUNNING PATTERN BOT SIMULATION ===")
    bot_script = os.path.join(os.path.dirname(__file__), 'simulate_pattern_bot.py')
    res_bot = subprocess.run([sys.executable, bot_script])
    if res_bot.returncode != 0:
        print("[FAIL] Pattern bot simulation failed.", file=sys.stderr)
        sys.exit(res_bot.returncode)

    print("\n[SUCCESS] Bank passed all statistical, bias, and pattern resistance audits.")

def display_stats():
    questions = load_bank()
    print(f"=== SAA-C03 QUESTION BANK OVERVIEW ===")
    print(f"Total questions: {len(questions)}")

    domains = Counter(q.get('domain', 'Unknown') for q in questions)
    print("\nDomain Distribution:")
    for d, cnt in sorted(domains.items()):
        pct = (cnt / len(questions)) * 100
        print(f"  - {d}: {cnt} questions ({pct:.1f}%)")

    sets = Counter(q.get('examSet', 'Unknown') for q in questions)
    print("\nExam Set Distribution:")
    for s, cnt in sorted(sets.items()):
        print(f"  - {s}: {cnt} questions")

    concepts = set(q.get('conceptId', q['id']) for q in questions)
    print(f"\nUnique Architecture Concepts: {len(concepts)}")

    all_services = [s for q in questions for s in q.get('services', [])]
    svc_counter = Counter(all_services)
    print(f"Total distinct service tags: {len(svc_counter)}")
    print("Top 15 AWS Services:")
    for svc, count in svc_counter.most_common(15):
        print(f"  - {svc}: {count} occurrences")

def main():
    parser = argparse.ArgumentParser(description="AWS SAA-C03 Exam Bank Pipeline CLI")
    subparsers = parser.add_subparsers(dest="command")

    subparsers.add_parser("validate-schema", help="Validate questions schema integrity")
    subparsers.add_parser("audit", help="Run full letter, length, and bot bias audits")
    subparsers.add_parser("stats", help="Display question bank statistics")
    subparsers.add_parser("generate", help="Regenerate the bank using build_zero_bias_exam_bank.py")

    args = parser.parse_args()

    if args.command == "validate-schema":
        validate_schema()
    elif args.command == "audit":
        validate_schema()
        run_audit()
    elif args.command == "stats":
        display_stats()
    elif args.command == "generate":
        gen_script = os.path.join(os.path.dirname(__file__), 'build_zero_bias_exam_bank.py')
        res = subprocess.run([sys.executable, gen_script])
        sys.exit(res.returncode)
    else:
        parser.print_help()

if __name__ == '__main__':
    main()
