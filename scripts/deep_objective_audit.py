import json
import re
from collections import Counter, defaultdict

with open('src/data/examQuestions.json', 'r', encoding='utf-8') as f:
    questions = json.load(f)

print(f"Total questions loaded: {len(questions)}")

# =========================================================================
# AUDIT DIMENSION 1: FILLER PHRASES & ARTIFICIAL PADDING
# =========================================================================
print("\n" + "="*70)
print("AUDIT DIMENSION 1: REPEATED FILLER PHRASES & ARTIFICIAL PADDING")
print("="*70)

correct_texts = []
distractor_texts = []

for q in questions:
    c_ids = set(q['correctAnswers'])
    for opt in q['options']:
        if opt['id'] in c_ids:
            correct_texts.append(opt['text'])
        else:
            distractor_texts.append(opt['text'])

# Extract all n-grams of 5-10 words that appear >= 3 times
from itertools import tee

def get_ngrams(text, n):
    words = re.findall(r'\b\w+\b', text.lower())
    return [' '.join(words[i:i+n]) for i in range(len(words)-n+1)]

dist_6grams = Counter()
for dt in distractor_texts:
    for g in set(get_ngrams(dt, 6)):
        dist_6grams[g] += 1

corr_6grams = Counter()
for ct in correct_texts:
    for g in set(get_ngrams(ct, 6)):
        corr_6grams[g] += 1

print("\nTop 6-grams appearing exclusively in distractors (> 3 times):")
suspicious_dist_phrases = []
for g, count in dist_6grams.most_common(50):
    if count >= 3 and corr_6grams[g] == 0:
        suspicious_dist_phrases.append((g, count))
        print(f"  [DISTRACTOR ONLY] ({count}x): '{g}'")

print("\nTop 6-grams appearing exclusively in correct answers (> 3 times):")
suspicious_corr_phrases = []
for g, count in corr_6grams.most_common(50):
    if count >= 3 and dist_6grams[g] == 0:
        suspicious_corr_phrases.append((g, count))
        print(f"  [CORRECT ONLY] ({count}x): '{g}'")

# =========================================================================
# AUDIT DIMENSION 2: DISTRACTOR REUSE ACROSS SETS
# =========================================================================
print("\n" + "="*70)
print("AUDIT DIMENSION 2: DISTRACTOR DUPLICATION / REUSE ACROSS SETS")
print("="*70)

# How many distractors in Set 2 were already seen in Set 1?
# In our catalog, each topic had 3 distractors and 4 correct variants.
# Does that mean topic X in Set 1, Set 2, Set 3, Set 4 has identical distractors?!
distractor_to_sets = defaultdict(set)
distractor_to_topics = defaultdict(set)

for q in questions:
    c_ids = set(q['correctAnswers'])
    for opt in q['options']:
        if opt['id'] not in c_ids:
            distractor_to_sets[opt['text']].add(q['examSet'])
            distractor_to_topics[opt['text']].add(q['title'])

reused_distractors = {text: sets for text, sets in distractor_to_sets.items() if len(sets) > 1}
print(f"Total distinct distractor texts: {len(distractor_to_sets)}")
print(f"Distractors reused across multiple sets: {len(reused_distractors)} / {len(distractor_to_sets)} ({len(reused_distractors)/len(distractor_to_sets)*100:.1f}%)")

if reused_distractors:
    sample_text = list(reused_distractors.keys())[0]
    print(f"Sample reused distractor (appears in {distractor_to_sets[sample_text]}):")
    print(f"  '{sample_text[:100]}...'")

# =========================================================================
# AUDIT DIMENSION 3: QUESTION-STEM TO ANSWER WORD OVERLAP (KEYWORD LEAK)
# =========================================================================
print("\n" + "="*70)
print("AUDIT DIMENSION 3: QUESTION-STEM KEYWORD LEAKS")
print("="*70)

# Measure word overlap between question stem and options
stem_leaks = 0
for q in questions:
    # Get last sentence of scenario + question
    q_stem = q['question'].lower()
    c_ids = set(q['correctAnswers'])
    
    # Check if a unique noun/service mentioned in the question appears in only ONE option
    # e.g. "Which CloudFront feature..." -> does only the correct answer contain "CloudFront"?
    services_in_question = ['cloudfront', 'dynamodb', 's3', 'kinesis', 'sqs', 'sns', 'aurora', 'rds', 'glue', 'athena', 'redshift', 'kms', 'secrets manager', 'parameter store', 'waf', 'shield', 'firehose', 'step functions']
    
    for svc in services_in_question:
        pattern = r'\b' + re.escape(svc) + r'\b'
        if re.search(pattern, q_stem):
            opts_with_svc = [opt['id'] for opt in q['options'] if re.search(pattern, opt['text'].lower())]
            if len(opts_with_svc) == 1 and opts_with_svc[0] in c_ids:
                stem_leaks += 1
                print(f"  [LEAK] {q['id']}: Question mentions '{svc}' and ONLY correct option [{opts_with_svc[0]}] contains it!")


print(f"Questions where a specific AWS service named in the question prompt appears ONLY in the correct answer: {stem_leaks} / {len(questions)}")

# =========================================================================
# AUDIT DIMENSION 4: OPTION GRAMMAR & PUNCTUATION IRREGULARITIES
# =========================================================================
print("\n" + "="*70)
print("AUDIT DIMENSION 4: PUNCTUATION, CAPITALIZATION & FORMATTING")
print("="*70)

punct_flaws = 0
for q in questions:
    c_ids = set(q['correctAnswers'])
    for opt in q['options']:
        text = opt['text'].strip()
        # Ends with period?
        if not text.endswith('.'):
            punct_flaws += 1
        # Starts with capital?
        if not text[0].isupper():
            punct_flaws += 1

print(f"Punctuation / Capitalization irregularities: {punct_flaws}")

# =========================================================================
# AUDIT DIMENSION 5: TOPIC CORRELATION ACROSS SETS (SAME TOPIC ORDER)
# =========================================================================
print("\n" + "="*70)
print("AUDIT DIMENSION 5: STRUCTURAL / SEQUENCE CORRELATION IN ORIGINAL JSON")
print("="*70)

set_topics = {}
for s in ['set-1', 'set-2', 'set-3', 'set-4']:
    set_topics[s] = [q['title'] for q in questions if q['examSet'] == s]

for i in range(1, 4):
    s_curr = f'set-{i}'
    s_next = f'set-{i+1}'
    same_order = sum(1 for a, b in zip(set_topics[s_curr], set_topics[s_next]) if a == b)
    print(f"Number of identical topic titles in the same position between {s_curr} and {s_next} (in JSON): {same_order} / 65")

# =========================================================================
# AUDIT DIMENSION 6: NEGATIVE / ABSOLUTE KEYWORDS
# =========================================================================
print("\n" + "="*70)
print("AUDIT DIMENSION 6: ABSOLUTE / EXTREME WORDS BIAS")
print("="*70)

absolutes = ['always', 'never', 'solely', 'completely', 'entirely', '100%', 'impossible']
for word in absolutes:
    in_corr = sum(1 for t in correct_texts if re.search(r'\b' + word + r'\b', t.lower()))
    in_dist = sum(1 for t in distractor_texts if re.search(r'\b' + word + r'\b', t.lower()))
    total = in_corr + in_dist
    if total > 0:
        print(f"Word '{word}': total {total} (Correct: {in_corr}, Distractor: {in_dist} -> {in_corr/total*100:.1f}% correct)")
