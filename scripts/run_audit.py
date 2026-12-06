# Comprehensive Audit Script for AWS SAA-C03 Question Bank & Application
import sys
import os
import re
import json
import statistics
from collections import Counter, defaultdict

BANK_PATH = os.path.join(os.path.dirname(__file__), '..', 'src', 'data', 'examQuestions.json')
with open(BANK_PATH, encoding='utf-8') as f:
    questions = json.load(f)

print(f"Loaded {len(questions)} questions.")

sets = ["set-1", "set-2", "set-3", "set-4"]

# 1. Integrity check
missing_fields = []
invalid_answers = []
mismatched_reasons = []
invalid_doc_links = []
duplicate_words = []
trivia_stems = []
formatting_issues = []
deprecated_terms = []
padding_tells = []

dup_re = re.compile(r'\b([a-zA-Z0-9_-]+)\s+\1\b', re.IGNORECASE)
trivia_prefixes = ['what is', 'which feature of', 'which of the following is an aws service']
deprecated_re = re.compile(
    r'(\baws\s+sso\b|\bcloudwatch\s+events\b|\belasticsearch\s+service\b|'
    r'\bkinesis\s+data\s+firehose\b|\bkinesis\s+data\s+analytics\b|\bs3\s+select\b|'
    r'\bsimple\s+workflow\s+service\b|\bsnowmobile\b|\blaunch\s+configuration\b)',
    re.IGNORECASE
)
padding_tail_re = re.compile(
    r'(\s+to prevent unauthorized data access\.|\s+to protect sensitive credentials\.|'
    r'\s+across all instances\.|\s+in aws\.|\s+across subnets\.|'
    r'\s+across all member accounts\.|\s+across all subnets\.|\s+in the vpc\.|\s+now\.)$',
    re.IGNORECASE
)

for q in questions:
    qid = q.get('id', 'unknown')
    for req in ['id', 'conceptId', 'examSet', 'title', 'domain', 'services', 'scenario', 'question', 'options', 'correctAnswers', 'explanation']:
        if req not in q or not q[req]:
            missing_fields.append((qid, req))
            
    corr = q.get('correctAnswers', [])
    opt_ids = [o.get('id') for o in q.get('options', [])]
    inc_reasons = q.get('explanation', {}).get('incorrectReasons', {})
    
    if q.get('isMultipleChoice'):
        if not corr or len(corr) != 2 or any(c not in ['A', 'B', 'C', 'D', 'E'] for c in corr):
            invalid_answers.append((qid, corr))
        if sorted(opt_ids) != ['A', 'B', 'C', 'D', 'E']:
            invalid_answers.append((qid, opt_ids))
        expected_dist_letters = [let for let in ['A', 'B', 'C', 'D', 'E'] if let not in corr]
        if sorted(list(inc_reasons.keys())) != sorted(expected_dist_letters):
            mismatched_reasons.append((qid, list(inc_reasons.keys()), expected_dist_letters))
    else:
        if not corr or len(corr) != 1 or corr[0] not in ['A', 'B', 'C', 'D']:
            invalid_answers.append((qid, corr))
        if sorted(opt_ids) != ['A', 'B', 'C', 'D']:
            invalid_answers.append((qid, opt_ids))
        expected_dist_letters = [let for let in ['A', 'B', 'C', 'D'] if let != corr[0]]
        if sorted(list(inc_reasons.keys())) != sorted(expected_dist_letters):
            mismatched_reasons.append((qid, list(inc_reasons.keys()), expected_dist_letters))

    # Doc link check
    doc_link = q.get('explanation', {}).get('awsDocLink', '')
    if not doc_link.startswith('https://docs.aws.amazon.com/'):
        invalid_doc_links.append((qid, doc_link))

    # Option formatting, padding tails & deprecated 2026-2027 terms check
    for opt in q.get('options', []):
        otxt = opt.get('text', '').strip()
        if not otxt or not otxt[0].isupper() or not otxt.endswith('.'):
            formatting_issues.append((qid, opt.get('id'), otxt[:50]))
        if padding_tail_re.search(otxt):
            padding_tells.append((qid, opt.get('id'), otxt[-45:]))

    # Duplicate words & deprecated terminology check
    texts_to_check = [
        q.get('title', ''), q.get('scenario', ''), q.get('question', ''),
        q.get('explanation', {}).get('summary', ''),
        q.get('explanation', {}).get('correctReason', '')
    ]
    for opt in q.get('options', []):
        texts_to_check.append(opt.get('text', ''))
    for rsn in inc_reasons.values():
        texts_to_check.append(rsn)
    for txt in texts_to_check:
        m = dup_re.search(txt)
        if m:
            duplicate_words.append((qid, m.group(0), txt[:60]))
        dm = deprecated_re.search(txt)
        if dm:
            deprecated_terms.append((qid, dm.group(0), txt[:60]))

    # Trivia stem check
    sc = q.get('scenario', '').strip().lower()
    if len(sc) < 100:
        trivia_stems.append((qid, f"Short scenario ({len(sc)} chars)"))
    for tp in trivia_prefixes:
        if sc.startswith(tp):
            trivia_stems.append((qid, f"Starts with trivia phrase '{tp}'"))

# 2. Letter Distribution (Single choice)
sc_questions = [q for q in questions if not q.get('isMultipleChoice')]
mc_questions = [q for q in questions if q.get('isMultipleChoice')]

letter_dist = {}
streaks = {}
excessive_streaks = []

for s in sets:
    set_sc = [q for q in sc_questions if q['examSet'] == s]
    cnt = Counter(q['correctAnswers'][0] for q in set_sc)
    letter_dist[s] = dict(cnt)
    max_streak = 1
    curr_streak = 1
    for i in range(1, len(set_sc)):
        if set_sc[i]['correctAnswers'][0] == set_sc[i-1]['correctAnswers'][0]:
            curr_streak += 1
            if curr_streak > max_streak:
                max_streak = curr_streak
        else:
            curr_streak = 1
    streaks[s] = max_streak
    if max_streak > 3:
        excessive_streaks.append((s, max_streak))

overall_letters = Counter(q['correctAnswers'][0] for q in sc_questions)
letter_dist['overall'] = dict(overall_letters)

# 3. Length Distribution & Ranks for Single-Choice
rank_dist = {}
corr_avg_lens = {}
dist_avg_lens = {}
diffs_per_q = {}
rank_imbalances = []

for s in sets:
    set_sc = [q for q in sc_questions if q['examSet'] == s]
    ranks = {1: 0, 2: 0, 3: 0, 4: 0}
    c_lens = []
    d_lens = []
    diffs = []
    
    for q in set_sc:
        corr_id = q['correctAnswers'][0]
        opt_map = {o['id']: len(o['text']) for o in q['options']}
        sorted_opts = sorted(opt_map.items(), key=lambda x: x[1], reverse=True)
        r = [k for k, v in sorted_opts].index(corr_id) + 1
        ranks[r] += 1
        
        c_len = opt_map[corr_id]
        d_len_vals = [v for k, v in opt_map.items() if k != corr_id]
        c_lens.append(c_len)
        d_lens.extend(d_len_vals)
        diffs.append(max(opt_map.values()) - min(opt_map.values()))
        
    rank_dist[s] = ranks
    corr_avg_lens[s] = round(statistics.mean(c_lens), 1)
    dist_avg_lens[s] = round(statistics.mean(d_lens), 1)
    diffs_per_q[s] = round(statistics.mean(diffs), 1)

    for r_num, r_count in ranks.items():
        if r_count < 12 or r_count > 16:
            rank_imbalances.append((s, r_num, r_count))

# Overall length ranks
overall_ranks = {1: 0, 2: 0, 3: 0, 4: 0}
all_c_lens = []
all_d_lens = []
all_diffs = []
for q in questions:
    opt_map = {o['id']: len(o['text']) for o in q['options']}
    sorted_opts = sorted(opt_map.items(), key=lambda x: x[1], reverse=True)
    for corr_id in q['correctAnswers']:
        r = [k for k, v in sorted_opts].index(corr_id) + 1
        if r in overall_ranks:
            overall_ranks[r] += 1
        c_len = opt_map[corr_id]
        all_c_lens.append(c_len)
    all_d_lens.extend([v for k, v in opt_map.items() if k not in q['correctAnswers']])
    all_diffs.append(max(opt_map.values()) - min(opt_map.values()))

# 4. Word predictability
corr_first_words = Counter()
dist_first_words = Counter()
for q in questions:
    for o in q['options']:
        w = o['text'].split()[0].rstrip('.,:;')
        if o['id'] in q['correctAnswers']:
            corr_first_words[w] += 1
        else:
            dist_first_words[w] += 1

word_predictability = {}
for w in corr_first_words:
    total_occurrences = corr_first_words[w] + dist_first_words.get(w, 0)
    if total_occurrences >= 10:
        correct_pct = corr_first_words[w] / total_occurrences * 100
        word_predictability[w] = {
            'correct_count': corr_first_words[w],
            'distractor_count': dist_first_words.get(w, 0),
            'total': total_occurrences,
            'correct_pct': round(correct_pct, 1)
        }

# 5. Domain Distribution per Set
domain_dist = {}
for s in sets:
    set_qs = [q for q in questions if q['examSet'] == s]
    d_cnt = Counter(q['domain'] for q in set_qs)
    domain_dist[s] = dict(d_cnt)

# Print Summary Results
print("\n=== AUDIT RESULTS ===")
print("\n1. Letter Distribution (Single Choice A/B/C/D):")
for s in sets:
    print(f"  {s}: {letter_dist[s]} (Max streak: {streaks[s]})")
print(f"  Overall: {letter_dist['overall']}")

print("\n2. Multi-Choice Questions:")
print(f"  Total MC questions: {len(mc_questions)} (8 per set across 4 sets)")
mc_pairs_cnt = Counter(tuple(q['correctAnswers']) for q in mc_questions)
print(f"  Pair combinations: {dict(mc_pairs_cnt)}")

print("\n3. Option Length Ranks (Single Choice, 1=Longest, 4=Shortest):")
for s in sets:
    r = rank_dist[s]
    print(f"  {s}: R1={r[1]} ({r[1]/57*100:.1f}%), R2={r[2]} ({r[2]/57*100:.1f}%), R3={r[3]} ({r[3]/57*100:.1f}%), R4={r[4]} ({r[4]/57*100:.1f}%) | Avg Corr: {corr_avg_lens[s]} chars, Avg Dist: {dist_avg_lens[s]} chars")

print(f"  Overall Avg Correct Length: {round(statistics.mean(all_c_lens), 1)} chars")
print(f"  Overall Avg Distractor Length: {round(statistics.mean(all_d_lens), 1)} chars")
print(f"  Overall Avg Max-Min Spread within a Question: {round(statistics.mean(all_diffs), 1)} chars")

print("\n4. Word Predictability (Top Verbs >= 10 occurrences):")
for w, info in sorted(word_predictability.items(), key=lambda x: x[1]['total'], reverse=True):
    print(f"  '{w}': {info['correct_count']}/{info['total']} correct ({info['correct_pct']}%) [Expected ~25%]")

print("\n5. Domain Distribution per Set:")
for s in sets:
    print(f"  {s}:")
    for d, c in domain_dist[s].items():
        print(f"    {d}: {c} questions ({c/65*100:.1f}%)")

# Final Quality Gate Verification
all_failures = []
if missing_fields:
    all_failures.append(f"{len(missing_fields)} missing fields")
if invalid_answers:
    all_failures.append(f"{len(invalid_answers)} invalid answers/options")
if mismatched_reasons:
    all_failures.append(f"{len(mismatched_reasons)} mismatched incorrect reasons")
if invalid_doc_links:
    all_failures.append(f"{len(invalid_doc_links)} invalid non-AWS doc links")
if duplicate_words:
    all_failures.append(f"{len(duplicate_words)} duplicate words (DUP)")
if trivia_stems:
    all_failures.append(f"{len(trivia_stems)} trivia stems")
if formatting_issues:
    all_failures.append(f"{len(formatting_issues)} option capitalization/punctuation issues: {formatting_issues[:5]}")
if deprecated_terms:
    all_failures.append(f"{len(deprecated_terms)} deprecated AWS terminology hits: {deprecated_terms[:5]}")
if padding_tells:
    all_failures.append(f"{len(padding_tells)} artificial padding tails: {padding_tells[:5]}")
if excessive_streaks:
    all_failures.append(f"Excessive answer letter streaks: {excessive_streaks}")
if rank_imbalances:
    all_failures.append(f"Rank count imbalances outside [12, 16]: {rank_imbalances}")

if all_failures:
    print(f"\n[FAILURE] Audit quality gate failed:")
    for f in all_failures:
        print(f"  - {f}", file=sys.stderr)
    sys.exit(1)
else:
    print("\n[SUCCESS] Audit completed with 0 errors and 0 warnings. All quality gates passed.")
    sys.exit(0)
