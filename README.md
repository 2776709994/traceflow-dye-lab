# Traceflow

An offline water lab that catches a correct answer for the wrong reason. Pick a pipe, commit to a rule, then watch a single measurement put that rule to the test.

## Inspiration

A student sees two outlet samples and picks the darker, fuller tank. A teacher marks the answer correct. What did the student actually understand?

For a class learning about water pollution, the difference matters. A pale discharge can carry more dye in a minute than a dark trickle. If the first question lets three different explanations win, grading the answer alone tells us very little.

## What it does

Open index.html in any modern browser. Try A and “Higher concentration.” A contains 32 mg and B contains 8 mg. Now change just one measurement. B collects nine liters instead of two. Its color stays the same, yet its 36 mg beats A's 32 mg. The student can literally count the difference. Each row is one liter and each dot is one milligram.

Restart and choose “Greater liquid volume.” The lab now holds both volumes fixed and changes a concentration. A student who already multiplies gets a reversal to check whether they can apply the rule again.

The third trial moves to a textile studio. Two very different mixtures carry equal mass. Students then create another equal pair with sliders and can print a record of their predictions, rules and results. All work stays in the tab.

## How it works

A small JavaScript search enumerates one-cell edits to a two-by-two table. Each measurement ranges from 1 to 10 in its own units. For a single-cue rule, the search freezes that cue and selects the smallest integer edit that flips the mass winner. For the product rule, it looks for a reversal across either input. Inline SVG renders both the measurements and their product without a server, sign-in or API key.

## The hardest design choice

A learner may choose an answer that conflicts with their stated rule. Traceflow shows the discrepancy and records both. A teacher can ask “How did you get there?” The software cannot infer a stable misconception from one click. The dot grid is a counting aid for homogeneous samples, not a model of particle locations or toxicity.

## Evaluation and next steps

The automated check covers all 729 three-trial response sequences and checks the reversal, the preserved cue, the answer key and the final feedback. A separate browser walkthrough checks both 360 and 1280 pixel layouts, dot totals and a student-built equal pair. Run python verify.py with Python Playwright and Chrome installed to reproduce the checks.

Learning impact is untested. In a classroom pilot, randomly assign learners to the adaptive lab or the same worked examples in a fixed order with equal time. A day later, give both groups an unseen problem without the rule menu. For example, compare 5 L at 6 mg/L with 9 L at 4 mg/L. Score one point for choosing the second sample and one for justifying it with both masses and units. Compare the share earning both points, especially among students whose first answer was correct with a single-cue explanation. If performance drops when the menu disappears, try having learners write their rule before seeing any choices.

## Built with

HTML, CSS, JavaScript, SVG, Python and Playwright. OpenAI Codex assisted with concept development, implementation, testing and writing.
