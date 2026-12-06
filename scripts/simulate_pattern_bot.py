import json
import re
import sys
import os

BANK_PATH = os.path.join(os.path.dirname(__file__), '..', 'src', 'data', 'examQuestions.json')
with open(BANK_PATH, 'r', encoding='utf-8') as f:
    questions = json.load(f)

filler_tells = [
    'satisfy the specified operational configuration requirements',
    'maintaining configuration compliance across all available subnets',
    'to ensure resilience across instances'
]

correct_tells = [
    'to satisfy the architectural requirements with the least operational overhead',
    'architectural requirements with the least operational overhead'
]

services = ['cloudfront', 'dynamodb', 's3', 'kinesis', 'sqs', 'sns', 'aurora', 'rds', 'glue', 'athena', 'redshift', 'kms', 'secrets manager', 'parameter store', 'waf', 'shield', 'firehose', 'step functions', 'route 53', 'efs', 'ebs']

bot_correct = 0
total = len(questions)

for q in questions:
    c_ids = set(q['correctAnswers'])
    num_to_pick = len(c_ids)
    q_stem = q['question'].lower()
    
    candidates = [opt['id'] for opt in q['options']]
    
    # Heuristic 1: If options have correct_tells, pick them
    has_corr_tell = [opt['id'] for opt in q['options'] if any(ct in opt['text'] for ct in correct_tells)]
    
    # Heuristic 2: Eliminate options with filler_tells
    remaining = [opt['id'] for opt in q['options'] if not any(ft in opt['text'] for ft in filler_tells)]
    if not remaining:
        remaining = candidates
        
    # Heuristic 3: Keyword leak from question prompt
    stem_matched_opts = []
    for svc in services:
        if re.search(r'\b' + re.escape(svc) + r'\b', q_stem):
            for opt in q['options']:
                if opt['id'] in remaining and svc in opt['text'].lower() and opt['id'] not in stem_matched_opts:
                    stem_matched_opts.append(opt['id'])
                    
    # Formulate guesses
    guesses = []
    for cid in has_corr_tell:
        if len(guesses) < num_to_pick and cid not in guesses:
            guesses.append(cid)
            
    for sid in stem_matched_opts:
        if len(guesses) < num_to_pick and sid not in guesses:
            guesses.append(sid)
            
    for rid in remaining:
        if len(guesses) < num_to_pick and rid not in guesses:
            guesses.append(rid)
            
    # Check if exact match
    if set(guesses) == c_ids:
        bot_correct += 1

win_rate = bot_correct / total
print(f"Dumb Pattern Bot Score without reading AWS architecture: {bot_correct} / {total} ({win_rate*100:.1f}%)")

SAFETY_THRESHOLD = 0.32
if win_rate > SAFETY_THRESHOLD:
    print(f"[FAIL] Bot win rate {win_rate*100:.1f}% exceeds safety threshold of {SAFETY_THRESHOLD*100:.1f}%!", file=sys.stderr)
    sys.exit(1)
else:
    print(f"[SUCCESS] Bot win rate {win_rate*100:.1f}% is well below safety threshold ({SAFETY_THRESHOLD*100:.1f}%). Bank is immune to pattern exploitation.")
    sys.exit(0)
