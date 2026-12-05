# SAT Practice

A web-based practice test system that follows the current digital SAT format
(see College Board's [test structure page](https://satsuite.collegeboard.org/sat/whats-on-the-test/structure)).
Built to help Nathan prepare for the real SAT.

## What's in it

- **Two full practice tests** (Test 1 and Test 2, chosen from a selector on the start screen).
- **Reading and Writing**: two modules, 27 questions each, 32 minutes each.
- **Math**: two modules, 22 questions each, 35 minutes each, with multiple-choice and student-produced (grid-in) answers.
- **Adaptive module 2**: the second module of each section is easier or harder depending on how module 1 went.
- Timers, flag-for-review, a built-in calculator plus a link to Desmos, a scored report at the end, and score history saved in the browser.

## Run it

It's a single static page, so any static web server works. It needs a server
(not double-clicking the file) because the questions are loaded from the JSON files.

```bash
python3 -m http.server 8000
# then open http://localhost:8000
```

### GitHub Pages

Settings → Pages → Source: "Deploy from a branch", branch `main`, folder `/ (root)`.
The app will be at `https://<your-username>.github.io/sat-practice/`.
(Pages on a private repository needs a paid GitHub plan; on a free plan, make the repo public first.)

## Layout

| Path | What it is |
| --- | --- |
| `index.html` | The whole app (HTML, CSS and JavaScript in one file) |
| `questions/` | Practice Test 1: `manifest.json` plus one JSON file per module |
| `questions/test2/` | Practice Test 2, same format |
| `answer-keys/` | Answer key with explanations for each test |
| `question-source/` | Python sources that generate the question JSON (`python3 build.py <output-dir>`) |

## Notes on scoring

College Board doesn't publish its exact scoring or routing rules, so these are estimates:
the app routes to the harder module 2 at 60% or more correct in module 1, and the
200–800 section scores are weighted by question difficulty. Treat scores as a rough guide.

All questions are original practice items written for this project, not official College Board questions.
