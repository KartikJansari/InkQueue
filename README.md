# InkQueue
A browser-based review-budget planner for teams evaluating handwritten-digit recognition. Compare two review policies on the same held-out predictions and see how many errors remain outside the queue.

## Run
Open index.html in a browser. Keep app.js, sample.js and style.css alongside it. No server, API key or installation is needed. For static hosting, publish these four files in the same directory.

## Use
Select the review order and move the budget slider. A small gap means the top two predicted digit scores are close. Low confidence means the top prediction itself has a small score. The table previews the first five queued items. Truth labels affect the evaluation only. The random baseline is an expectation for a uniformly random review queue, not a simulated draw.

## Reproduce the benchmark
Install Python with scikit-learn==1.9.1 and NumPy. Run `python reproduce.py`. The script regenerates sample.js and prints both strategies at budgets 10, 25 and 50 for seeds 42, 7, 19, 73 and 101. It uses stratified 70/30 splits, pixels divided by 16, and multinomial logistic regression. The main split has 18 errors in 540 test items. At budget 25, margin finds 11 and confidence finds 9. At 50 they find 12 and 13. At zero both find none; reviewing all 540 finds all 18.

## Scope and credits
This is a retrospective benchmark viewer. It uses precomputed predictions and does not accept new images. The split is by sample; performance on unseen writers, complete documents and real reviewer speed is unmeasured. Overlapping repeated splits are sensitivity checks.
- Dataset: [UCI Optical Recognition of Handwritten Digits](https://archive.ics.uci.edu/dataset/80/optical+recognition+of+handwritten+digits), E. Alpaydin and C. Kaynak. The fixture holds derived scores and reference labels from [scikit-learn digits](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_digits.html). Dataset attribution and [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) apply to the underlying data.
- Ranking methods: Burr Settles, [Active Learning Literature Survey](https://burrsettles.com/pub/settles.activelearning.pdf), section 3.1. This experiment evaluates fixed-model errors without retraining.
- Original software: MIT license, see LICENSE.
