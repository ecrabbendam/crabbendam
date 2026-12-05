"""Helpers for authoring SAT questions.

mc(): choices are given with the CORRECT answer first; build.py places it
at a balanced pseudo-random position (or sorts numeric choices ascending).
Explanations therefore never refer to letters, only to choice text.
"""

DOMAINS = {
    # Reading and Writing
    "Words in Context": "Craft and Structure",
    "Text Structure and Purpose": "Craft and Structure",
    "Cross-Text Connections": "Craft and Structure",
    "Central Ideas and Details": "Information and Ideas",
    "Command of Evidence (Textual)": "Information and Ideas",
    "Command of Evidence (Quantitative)": "Information and Ideas",
    "Inferences": "Information and Ideas",
    "Boundaries": "Standard English Conventions",
    "Form, Structure, and Sense": "Standard English Conventions",
    "Transitions": "Expression of Ideas",
    "Rhetorical Synthesis": "Expression of Ideas",
    # Math
    "Linear equations in one variable": "Algebra",
    "Linear equations in two variables": "Algebra",
    "Linear functions": "Algebra",
    "Systems of two linear equations in two variables": "Algebra",
    "Linear inequalities in one or two variables": "Algebra",
    "Equivalent expressions": "Advanced Math",
    "Nonlinear equations in one variable and systems of equations in two variables": "Advanced Math",
    "Nonlinear functions": "Advanced Math",
    "Ratios, rates, proportional relationships, and units": "Problem-Solving and Data Analysis",
    "Percentages": "Problem-Solving and Data Analysis",
    "One-variable data: distributions and measures of center and spread": "Problem-Solving and Data Analysis",
    "Two-variable data: models and scatterplots": "Problem-Solving and Data Analysis",
    "Probability and conditional probability": "Problem-Solving and Data Analysis",
    "Inference from sample statistics and margin of error": "Problem-Solving and Data Analysis",
    "Evaluating statistical claims: observational studies and experiments": "Problem-Solving and Data Analysis",
    "Area and volume": "Geometry and Trigonometry",
    "Lines, angles, and triangles": "Geometry and Trigonometry",
    "Right triangles and trigonometry": "Geometry and Trigonometry",
    "Circles": "Geometry and Trigonometry",
}

# short aliases
WIC = "Words in Context"
TSP = "Text Structure and Purpose"
CTC = "Cross-Text Connections"
CID = "Central Ideas and Details"
COET = "Command of Evidence (Textual)"
COEQ = "Command of Evidence (Quantitative)"
INF = "Inferences"
BND = "Boundaries"
FSS = "Form, Structure, and Sense"
TRN = "Transitions"
SYN = "Rhetorical Synthesis"

LIN1 = "Linear equations in one variable"
LIN2 = "Linear equations in two variables"
LINF = "Linear functions"
SYS = "Systems of two linear equations in two variables"
INEQ = "Linear inequalities in one or two variables"
EQX = "Equivalent expressions"
NLEQ = "Nonlinear equations in one variable and systems of equations in two variables"
NLF = "Nonlinear functions"
RATIO = "Ratios, rates, proportional relationships, and units"
PCT = "Percentages"
DATA1 = "One-variable data: distributions and measures of center and spread"
DATA2 = "Two-variable data: models and scatterplots"
PROB = "Probability and conditional probability"
MOE = "Inference from sample statistics and margin of error"
STUDY = "Evaluating statistical claims: observational studies and experiments"
AREA = "Area and volume"
LAT = "Lines, angles, and triangles"
TRIG = "Right triangles and trigonometry"
CIRC = "Circles"


def mc(skill, diff, passage, stem, choices, expl, note=None, table=None):
    assert skill in DOMAINS, skill
    assert diff in ("easy", "medium", "hard"), diff
    assert len(choices) == 4 and len(set(choices)) == 4, choices
    return dict(skill=skill, difficulty=diff, type="mcq", passage=passage,
                stem=stem, raw_choices=list(choices), explanation=expl,
                review_note=note, table=table)


def spr(skill, diff, stem, answers, expl, note=None, table=None, passage=None):
    assert skill in DOMAINS, skill
    assert diff in ("easy", "medium", "hard"), diff
    if isinstance(answers, str):
        answers = [answers]
    return dict(skill=skill, difficulty=diff, type="spr", passage=passage,
                stem=stem, answer=list(answers), explanation=expl,
                review_note=note, table=table)


def tbl(title, headers, rows):
    return dict(title=title, headers=headers, rows=rows)
