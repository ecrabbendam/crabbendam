import json, random, sys, os
from collections import Counter
from fractions import Fraction
from common import DOMAINS

import rw_m1, rw_m2easy, rw_m2hard, math_m1, math_m2easy, math_m2hard

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

MODULES = [
    ("rw", "m1", rw_m1, 32, 27),
    ("rw", "m2-easy", rw_m2easy, 32, 27),
    ("rw", "m2-hard", rw_m2hard, 32, 27),
    ("math", "m1", math_m1, 35, 22),
    ("math", "m2-easy", math_m2easy, 35, 22),
    ("math", "m2-hard", math_m2hard, 35, 22),
]
RW_ORDER = ["Craft and Structure", "Information and Ideas", "Standard English Conventions", "Expression of Ideas"]
LETTERS = "ABCD"


def numeric(s):
    t = s.replace("−", "-").replace("$", "").replace("°", "").replace(",", "").replace("π", "").strip()
    if t in ("", "-"):
        t = t + "1"
    try:
        return Fraction(t)
    except Exception:
        return None


def place(q, pos):
    raw = q.pop("raw_choices")
    correct = raw[0]
    nums = [numeric(c) for c in raw]
    same_pi = len({("π" in c) for c in raw}) == 1
    if all(n is not None for n in nums) and same_pi:
        order = sorted(raw, key=lambda c: numeric(c))
    else:
        others = raw[1:]
        order = others[:pos] + [correct] + others[pos:]
    q["choices"] = [{"id": LETTERS[i], "text": c} for i, c in enumerate(order)]
    q["answer"] = LETTERS[order.index(correct)]


problems = []
manifest_modules = []
all_mods = {}
for section, module, src, minutes, expected in MODULES:
    qs = [dict(q) for q in src.QUESTIONS]
    name = f"{section}-{module}"
    if len(qs) != expected:
        problems.append(f"{name}: {len(qs)} questions, expected {expected}")
    n_mc = sum(q["type"] == "mcq" for q in qs)
    rng = random.Random(name)
    positions = ([0, 1, 2, 3] * 10)[:n_mc]
    rng.shuffle(positions)
    out = []
    pi = 0
    for i, q in enumerate(qs, 1):
        q["domain"] = DOMAINS[q["skill"]]
        if q["type"] == "mcq":
            place(q, positions[pi]); pi += 1
        else:
            q["choices"] = None
        rec = {
            "id": f"t2-{name}-{i:02d}", "number": i, "domain": q["domain"], "skill": q["skill"],
            "difficulty": q["difficulty"], "type": q["type"], "passage": q["passage"],
            "table": q["table"], "stem": q["stem"], "choices": q["choices"], "answer": q["answer"],
            "explanation": q["explanation"], "review_note": q["review_note"],
        }
        out.append(rec)
    # checks
    if section == "rw":
        idx = [RW_ORDER.index(q["domain"]) for q in out]
        if idx != sorted(idx):
            problems.append(f"{name}: RW domains out of order")
        if any(q["type"] != "mcq" for q in out):
            problems.append(f"{name}: RW has non-mcq")
    for q in out:
        if "______" in (q["passage"] or "") and q["skill"] not in ("Words in Context", "Boundaries", "Form, Structure, and Sense", "Transitions", "Inferences", "Command of Evidence (Quantitative)"):
            problems.append(f"{q['id']}: unexpected blank")
    all_mods[name] = out
    with open(os.path.join(OUT, f"{name}.json"), "w") as f:
        json.dump({"section": section, "module": module, "time_minutes": minutes, "questions": out}, f, ensure_ascii=False, indent=1)
    manifest_modules.append({
        "file": f"{name}.json", "section": section, "module": module, "time_minutes": minutes,
        "question_count": len(out),
        "domain_counts": dict(Counter(q["domain"] for q in out)),
        "difficulty_counts": dict(Counter(q["difficulty"] for q in out)),
        "spr_count": sum(q["type"] == "spr" for q in out),
        "answer_letter_counts": dict(sorted(Counter(q["answer"] for q in out if q["type"] == "mcq").items())),
    })

manifest = {
    "title": "Original Digital SAT Practice Test 2",
    "version": "1.0-draft",
    "created": "2026-12-05",
    "source_note": "All questions are original practice items written to match the published digital SAT structure. None are copied from College Board materials, and none repeat questions from Practice Test 1.",
    "sections": [
        {"id": "rw", "name": "Reading and Writing", "modules": ["rw-m1", "rw-m2-easy", "rw-m2-hard"], "time_minutes_per_module": 32, "questions_per_module": 27},
        {"id": "math", "name": "Math", "modules": ["math-m1", "math-m2-easy", "math-m2-hard"], "time_minutes_per_module": 35, "questions_per_module": 22, "calculator_allowed": True},
    ],
    "break_minutes_between_sections": 10,
    "routing": {
        "rule": "After module 1 of a section, route to m2-hard if the student answered at least 60% of module 1 correctly; otherwise route to m2-easy.",
        "threshold_fraction_correct": 0.6,
        "review_note": "College Board does not publish its routing cutoff; 60% is an estimate.",
    },
    "pretest_note": "The real test includes a few unscored pretest questions in each module. In this set every question counts.",
    "modules": manifest_modules,
}
with open(os.path.join(OUT, "manifest.json"), "w") as f:
    json.dump(manifest, f, ensure_ascii=False, indent=1)

print("PROBLEMS:", problems or "none")
for m in manifest_modules:
    print(m["file"], m["question_count"], m["domain_counts"], m["difficulty_counts"], "spr", m["spr_count"], m["answer_letter_counts"])

# readable answer key
TITLES = {"rw-m1": "Reading and Writing, Module 1", "rw-m2-easy": "Reading and Writing, Module 2 (easier)",
          "rw-m2-hard": "Reading and Writing, Module 2 (harder)", "math-m1": "Math, Module 1",
          "math-m2-easy": "Math, Module 2 (easier)", "math-m2-hard": "Math, Module 2 (harder)"}
lines = ["# Original Digital SAT Practice Test 2: questions, answers, and explanations", "",
         "Written for Nathan. All questions are original and none repeat Practice Test 1. Each section has a module 1 and two versions of module 2; a student takes module 1 and then either the easier or the harder module 2, depending on how module 1 went.", "",
         "## Answer key at a glance", ""]
for name, qs in all_mods.items():
    keys = ", ".join(f"{q['number']} {q['answer'] if q['type']=='mcq' else q['answer'][0]}" for q in qs)
    lines.append(f"**{TITLES[name]}:** {keys}")
    lines.append("")
for name, qs in all_mods.items():
    lines += ["---", "", f"## {TITLES[name]}", ""]
    for q in qs:
        lines.append(f"### {q['number']}. {q['skill']} ({q['difficulty']})")
        lines.append("")
        if q["passage"]:
            for para in q["passage"].split("\n"):
                lines.append(f"> {para}" if para else ">")
            lines.append("")
        if q["table"]:
            t = q["table"]
            lines.append(f"*{t['title']}*")
            lines.append("")
            lines.append("| " + " | ".join(t["headers"]) + " |")
            lines.append("|" + "---|" * len(t["headers"]))
            for r in t["rows"]:
                lines.append("| " + " | ".join(r) + " |")
            lines.append("")
        lines.append(q["stem"].replace("\n", "  \n"))
        lines.append("")
        if q["choices"]:
            for c in q["choices"]:
                lines.append(f"- {c['id']}) {c['text']}")
            lines.append("")
            lines.append(f"**Answer: {q['answer']}.** {q['explanation']}")
        else:
            lines.append("*Student-produced response (enter your answer).*")
            lines.append("")
            lines.append(f"**Answer: {q['answer'][0]}.** {q['explanation']}")
        if q["review_note"]:
            lines.append("")
            lines.append(f"*Note: {q['review_note']}*")
        lines.append("")
with open(os.path.join(OUT, "answer-key-and-explanations.md"), "w") as f:
    f.write("\n".join(lines))
