#!/usr/bin/env python3
"""
Human Writing Standard Linter & Pre-Production Script Gate (`human_writing_standard_linter.py`).

Audits any long-form Stickman Explainer script across the 5 mandatory pillars:
1. AI-Style Transitions & Ornate Metaphor Control
2. Punchline Density & End-of-Paragraph Restraint
3. Honest Scientific Authority (Zero Fake Drama)
4. Storytelling Rhythm & Paragraph Asymmetry
5. Narrator Personality (Zero Try-Hard Slang or Hyperbolic Acting Cues)
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

BANNED_AI_TRANSITIONS = [
    (r"\bhere['’]s the (?:crazy|wild|weird|interesting|scary|funny) (?:part|thing|catch)\b", "AI signposting transition ('here's the crazy/interesting part')"),
    (r"\bnow,?\s+you (?:might|may) be (?:thinking|wondering|asking)\b", "AI meta-transition ('Now, you might be thinking...')"),
    (r"\bwhat they (?:discovered|found|saw)[^.?!]{0,25}\bwas (?:wild|crazy|insane|shocking|mind-blowing)\b", "Sensationalized research transition ('what they found was wild')"),
    (r"\bthe hidden catch\b", "AI cliffhanger phrase ('the hidden catch')"),
    (r"\breason number (?:one|two|three) is something you might not expect\b", "AI listicle hype ('Reason number one is something you might not expect')"),
    (r"\bbecause here['’]s the (?:funny )?irony\b", "AI summary announcer ('Because here's the funny irony')"),
    (r"\bthink about it like this\b", "AI analogy announcer ('Think about it like this')"),
    (r"\bin normal human english\b", "AI translation cliché ('in normal human English')"),
]

BANNED_TRYHARD_METAPHORS_AND_SLANG = [
    (r"\baggressively,\s*brilliantly\b", "Double-adverb AI hyperbole ('aggressively, brilliantly')"),
    (r"\bhacking through the jungle with a machete\b", "Over-ornate metaphor ('hacking through the jungle with a machete')"),
    (r"\bwd-40 of (?:human )?civilization\b", "Hackneyed essay metaphor ('WD-40 of civilization')"),
    (r"\bpredictive text on a (?:phone )?keyboard\b", "Over-explained tech metaphor ('predictive text on a phone keyboard')"),
    (r"\bsocial lubrication\b", "Cliché sociology buzzword ('social lubrication')"),
    (r"\bwrites a check\b|\bcashing it\b", "Cliché idiom ('mouth writes a check / cashing it')"),
    (r"\b(?:boom\.\s*done\.|stupidly simple|praying to god|looks? unhinged|need a software update|pigeons have feelings)\b", "Try-hard slang or forced millennial quirk humor"),
    (r"\b(?:bro|man,\s+that['’]s crazy|seriously,\s+think about)\b", "Forced casual filler slang ('bro / man, that's crazy / seriously, think about')"),
]

BANNED_FAKE_SCIENTIFIC_DRAMA = [
    (r"\b(?:shocked everyone|landmark brain-scanning study|bizarre glitch|numbers were kind of uncomfortable)\b", "Manufactured scientific drama; report findings with calm accuracy"),
]


def strip_direction_tags(raw_text: str) -> str:
    return re.sub(r"\[[^\]]+\]", "", raw_text)


def audit_script(raw_text: str) -> dict:
    clean_text = strip_direction_tags(raw_text)
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", clean_text) if p.strip()]
    if len(paragraphs) == 1:
        # Single-block mode: segment by long pauses `[pause 0.6..0.8s]`
        paragraphs = [strip_direction_tags(p).strip() for p in re.split(r"\[pause 0\.[678]\d*s[^\]]*\]", raw_text) if strip_direction_tags(p).strip()]

    issues: list[dict] = []

    # Pillar 1: AI transitions & ornate metaphors
    for pat, label in BANNED_AI_TRANSITIONS:
        for m in re.finditer(pat, clean_text, flags=re.IGNORECASE):
            issues.append({"pillar": "1_ai_transitions", "severity": "ERROR", "match": m.group(0), "reason": label})

    for pat, label in BANNED_TRYHARD_METAPHORS_AND_SLANG:
        for m in re.finditer(pat, clean_text, flags=re.IGNORECASE):
            issues.append({"pillar": "1_and_5_metaphor_or_slang", "severity": "ERROR", "match": m.group(0), "reason": label})

    # Staccato short-question drama ("The second time? Smaller. By the fifth time? Gone.")
    staccato_q = re.findall(r"(?:The second time\?|By the fifth|And the third one\?)", clean_text, flags=re.IGNORECASE)
    if len(staccato_q) >= 1:
        issues.append({
            "pillar": "1_ai_transitions",
            "severity": "ERROR",
            "match": staccato_q[0],
            "reason": "Staccato rhetorical question fragment ('The second time? ...'); use complete, calm declarative sentences.",
        })

    # Pillar 2: Punchline & exclamation density
    exclamations = len(re.findall(r"!", clean_text))
    words = re.findall(r"\b[\w'’]+\b", clean_text)
    word_count = len(words)
    if exclamations > max(2, word_count // 650):
        issues.append({
            "pillar": "2_punchline_density",
            "severity": "WARNING",
            "match": f"{exclamations} exclamation marks",
            "reason": f"Too many exclamation marks ({exclamations} in {word_count} words); keep tone understated and observational.",
        })

    # Pillar 3: Fake scientific authority / manufactured drama
    for pat, label in BANNED_FAKE_SCIENTIFIC_DRAMA:
        for m in re.finditer(pat, clean_text, flags=re.IGNORECASE):
            issues.append({"pillar": "3_scientific_authority", "severity": "ERROR", "match": m.group(0), "reason": label})

    # Pillar 4: Storytelling rhythm & paragraph asymmetry
    para_word_counts = [len(re.findall(r"\b[\w'’]+\b", p)) for p in paragraphs if p]
    if len(para_word_counts) >= 4:
        std_wc = (sum((x - (sum(para_word_counts) / len(para_word_counts))) ** 2 for x in para_word_counts) / len(para_word_counts)) ** 0.5
    else:
        std_wc = 0.0

    # Pillar 5: Sentence-1 Thumbnail Hook check
    sentences = [s.strip() for s in re.split(r"(?<=[.?!])\s+", clean_text.strip()) if s.strip()]
    first_sentence = sentences[0] if sentences else ""
    first_has_hook = ("?" in first_sentence) or ("why" in first_sentence.lower() and "lie" in first_sentence.lower())
    if not first_has_hook:
        issues.append({
            "pillar": "5_opening_hook_lock",
            "severity": "ERROR",
            "match": first_sentence[:80],
            "reason": "Sentence 1 must directly state the core question or hook topic from the Title/Thumbnail.",
        })

    errors = [i for i in issues if i["severity"] == "ERROR"]
    warnings = [i for i in issues if i["severity"] == "WARNING"]

    return {
        "passed": len(errors) == 0,
        "word_count": word_count,
        "estimated_duration_min": round(word_count / 185.0, 2),
        "section_count": len(para_word_counts),
        "section_word_counts": para_word_counts,
        "rhythm_asymmetry_std_words": round(std_wc, 1),
        "exclamation_count": exclamations,
        "error_count": len(errors),
        "warning_count": len(warnings),
        "issues": issues,
    }


if __name__ == "__main__":
    target = Path(sys.argv[1])
    report = audit_script(target.read_text(encoding="utf-8"))
    print(json.dumps(report, indent=2, ensure_ascii=False))
    sys.exit(0 if report["passed"] else 1)
