# Book companion

These 68 notebooks accompany *Statistical Learning, Language Models, and Governed Agents: Methods and Applications in Banking* by Agus Sudjianto. They follow the parts, chapters and sections of the book. The [companion page](https://knowlytix.ai/books/notebooks/) lists the same notebooks with a search.

**These are public adaptations.** Each notebook teaches the method of a section with new code and small synthetic data, so its numbers differ from the results printed in the book. Some labs replace a large pretrained model with a small one or with replies written for the example. Each chapter guide states what was simplified.

The [package tutorials](../notebooks/README.md) are a separate collection. They introduce MoDeVa Core one method at a time and do not follow the book.

## Running a notebook

**In Colab**, choose *Open in Colab*, sign in with a Google account and select *Run all*. The first code cell installs the packages. If Colab asks for a restart after the installation, restart the session and run the remaining cells. No notebook needs a GPU, an API key or a model download.

**On your own computer**, use CPython 3.12 or 3.13 on a [supported platform](../docs/installation.md). The following commands use a Linux shell.

```bash
git clone --depth 1 https://github.com/knowlytix/modeva-core.git
cd modeva-core
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install jupyterlab
jupyter lab book
```

## Labs by chapter

Lab numbers start again on each day of the course, as they do in the book. Two labs may share a section.

### Part I. Interpretable Predictive Models

**[Chapter 1. Interpretable Gradient Boosting Model](ch01/README.md)**

| Section | Lab | Notebook | Run |
|---|---|---|---|
| 1.1 | Day 1, Lab 01 | [The Credit Decision and Its Data](ch01/01-credit-decision-and-data.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch01/01-credit-decision-and-data.ipynb) |
| 1.2 | Day 1, Lab 02 | [How Gradient Boosting Builds a Credit Score](ch01/02-how-gradient-boosting-builds-a-score.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch01/02-how-gradient-boosting-builds-a-score.ipynb) |
| 1.3 | Day 1, Lab 03 | [Interactions and Purification: The Score as Curves and Pairs](ch01/03-interactions-purification.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch01/03-interactions-purification.ipynb) |
| 1.4 | Day 1, Lab 04 | [Monotonicity and Constraints: Checking the Score's Direction](ch01/04-monotonicity-and-constraints.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch01/04-monotonicity-and-constraints.ipynb) |

**[Chapter 2. Probability Calibration and Decision Rules](ch02/README.md)**

| Section | Lab | Notebook | Run |
|---|---|---|---|
| 2.1 | Day 1, Lab 05 | [Population Calibration and the Lending Cut-off](ch02/05-population-calibration.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch02/05-population-calibration.ipynb) |
| 2.2 | Day 1, Lab 06 | [Explaining One Decline](ch02/06-applicant-explanations-and-aarc.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch02/06-applicant-explanations-and-aarc.ipynb) |
| 2.3 | Day 1, Lab 07 | [Finding Borrower Types with a Mixture of Experts](ch02/07-mixture-of-experts.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch02/07-mixture-of-experts.ipynb) |

### Part II. Learning from Tables and Sequences

**[Chapter 3. Attention and In-Context Learning](ch03/README.md)**

| Section | Lab | Notebook | Run |
|---|---|---|---|
| 3.1 | Day 2, Lab 01 | [Attention as a Kernel-Weighted Average](ch03/01-attention-as-kernel.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch03/01-attention-as-kernel.ipynb) |
| 3.2 | Day 2, Lab 02 | [In-Context Learning and Residual Attention](ch03/02-icl-and-residual-attention.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch03/02-icl-and-residual-attention.ipynb) |
| 3.3 | Day 2, Lab 03 | [Inside a Tabular In-Context Model](ch03/03-kumo-architecture-and-icl.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch03/03-kumo-architecture-and-icl.ipynb) |

**[Chapter 4. Context Selection and Model Adaptation](ch04/README.md)**

| Section | Lab | Notebook | Run |
|---|---|---|---|
| 4.1 | Day 2, Lab 04 | [Choosing a Context for Credit Decisions](ch04/04-context-selection.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch04/04-context-selection.ipynb) |
| 4.2 | Day 2, Lab 05 | [Which Past Applicants Moved a Prediction?](ch04/05-deletion-and-gradient.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch04/05-deletion-and-gradient.ipynb) |
| 4.3 | Day 2, Lab 06 | [Functional ANOVA Fitted Directly](ch04/06-fanova-direct.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch04/06-fanova-direct.ipynb) |
| 4.3 | Day 2, Lab 07 | [Functional ANOVA Stored as Tables](ch04/07-fanova-projection.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch04/07-fanova-projection.ipynb) |
| 4.4 | Day 2, Lab 08 | [When Fine-Tuning Helps](ch04/08-fine-tuning.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch04/08-fine-tuning.ipynb) |

**[Chapter 5. Time Series Forecasting and Conformal Prediction](ch05/README.md)**

| Section | Lab | Notebook | Run |
|---|---|---|---|
| 5.1 | Day 2, Lab 09 | [Forecasting Electricity Load with Time Columns and Safe Lags](ch05/09-kumo-time-and-lags.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch05/09-kumo-time-and-lags.ipynb) |
| 5.1 | Day 2, Lab 10 | [A Small Patch Transformer and the Rolling Origin](ch05/10-chronos3.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch05/10-chronos3.ipynb) |
| 5.2 | Day 2, Lab 11 | [Prediction Intervals That Hold within Groups](ch05/11-conditional-conformal.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch05/11-conditional-conformal.ipynb) |

**[Chapter 6. Feature Learning from Event Histories](ch06/README.md)**

| Section | Lab | Notebook | Run |
|---|---|---|---|
| 6.1 | Day 3, Lab 01 | [Every History Summary Is a Weighted Sum](ch06/01-histories-and-fixed-heads.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch06/01-histories-and-fixed-heads.ipynb) |
| 6.2 | Day 3, Lab 02 | [Learning Windows and Thresholds from Default Flags](ch06/02-learned-temporal-heads.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch06/02-learned-temporal-heads.ipynb) |
| 6.2 | Day 3, Lab 03 | [Conditions That Must Hold in the Same Month](ch06/03-pair-heads-and-interactions.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch06/03-pair-heads-and-interactions.ipynb) |
| 6.3 | Day 3, Lab 04 | [Reading a History Score Term by Term](ch06/04-interpretation-and-model-handoff.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch06/04-interpretation-and-model-handoff.ipynb) |
| 6.3 | Day 3, Lab 05 | [Passing Learned History Summaries to Gradient Boosting](ch06/05-temporal-features-into-gbdt-core.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch06/05-temporal-features-into-gbdt-core.ipynb) |
| 6.4 | Day 3, Lab 06 | [Transactions That Arrive at Irregular Times](ch06/06-irregular-time-and-regression.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch06/06-irregular-time-and-regression.ipynb) |

**[Chapter 7. Generative Models for Event Sequences](ch07/README.md)**

| Section | Lab | Notebook | Run |
|---|---|---|---|
| 7.1 | Day 3, Lab 07 | [Card Transactions as Tokens](ch07/07-transactions-to-tokens.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch07/07-transactions-to-tokens.ipynb) |
| 7.2 | Day 3, Lab 08 | [Causal Attention over Earlier Tokens](ch07/08-causal-attention.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch07/08-causal-attention.ipynb) |
| 7.3 | Day 3, Lab 09 | [Training a Small Generative Transformer](ch07/09-train-and-check-gpt.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch07/09-train-and-check-gpt.ipynb) |
| 7.4 | Day 3, Lab 10 | [Generating Card Histories and Reusing Past Work](ch07/10-generate-and-cache.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch07/10-generate-and-cache.ipynb) |
| 7.5 | Day 3, Lab 11 | [Fraud Scores from Learned Summaries and from a Generative Transformer](ch07/11-fraud-gpt-against-heads.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch07/11-fraud-gpt-against-heads.ipynb) |

### Part III. Model Validation and Monitoring

**[Chapter 8. Weakness Detection and Repair](ch08/README.md)**

| Section | Lab | Notebook | Run |
|---|---|---|---|
| 8.1 | Day 4, Lab 01 | [Applicant Roles and a Baseline Credit Score](ch08/01-roles-and-baseline.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch08/01-roles-and-baseline.ipynb) |
| 8.2 | Day 4, Lab 02 | [Finding a Weak Region and Confirming It](ch08/02-find-weak-regions.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch08/02-find-weak-regions.ipynb) |
| 8.3 | Day 4, Lab 03 | [Testing a Model Repair with a Rule Fixed in Advance](ch08/03-test-repairs.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch08/03-test-repairs.ipynb) |

**[Chapter 9. Distribution Shift and Model Monitoring](ch09/README.md)**

| Section | Lab | Notebook | Run |
|---|---|---|---|
| 9.1 | Day 4, Lab 04 | [Measuring Three Kinds of Drift](ch09/04-measure-drift.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch09/04-measure-drift.ipynb) |
| 9.2 | Day 4, Lab 05 | [When Does Drift Damage the Score?](ch09/05-drift-damage.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch09/05-drift-damage.ipynb) |
| 9.3 | Day 4, Lab 06 | [Responding to Drift and Setting Alarm Thresholds](ch09/06-monitor-and-respond.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch09/06-monitor-and-respond.ipynb) |

**[Chapter 10. Fairness Assessment and Policy Evaluation](ch10/README.md)**

| Section | Lab | Notebook | Run |
|---|---|---|---|
| 10.1 | Day 4, Lab 07 | [The Adverse Impact Ratio and an Accurate Score](ch10/07-fairness-basics.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch10/07-fairness-basics.ipynb) |
| 10.2 | Day 4, Lab 08 | [Searching for a Context That Narrows the Approval Gap](ch10/08-context-search.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch10/08-context-search.ipynb) |
| 10.3 | Day 4, Lab 09 | [Confirming the Policy on New Applicants and under Drift](ch10/09-confirm-under-drift.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch10/09-confirm-under-drift.ipynb) |

### Part IV. Language Model

**[Chapter 11. Classification by Prompting](ch11/README.md)**

| Section | Lab | Notebook | Run |
|---|---|---|---|
| 11.1 | Day 5, Lab 01 | [Tokens and Next-Token Prediction in a Small Language Model](ch11/01-pretrained-slm.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch11/01-pretrained-slm.ipynb) |
| 11.2 | Day 5, Lab 02 | [Preparing Complaint Data for a Fair Test](ch11/02-complaint-data.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch11/02-complaint-data.ipynb) |
| 11.3 | Day 5, Lab 03 | [A Prompted Baseline from Answer Probabilities](ch11/03-prompted-baseline.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch11/03-prompted-baseline.ipynb) |
| 11.4 | Day 5, Lab 03B | [Prompt Optimization by Discovery](ch11/03b-prompt-discovery.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch11/03b-prompt-discovery.ipynb) |
| 11.5 | Day 5, Lab 04 | [Calibrated Decisions from Lettered Options](ch11/04-calibrated-decisions.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch11/04-calibrated-decisions.ipynb) |

**[Chapter 12. Language Model Fine-Tuning and Evaluation](ch12/README.md)**

| Section | Lab | Notebook | Run |
|---|---|---|---|
| 12.1 | Day 5, Lab 05 | [Count the Loss on the Answer Only](ch12/05-sft-data.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch12/05-sft-data.ipynb) |
| 12.2 | Day 5, Lab 06 | [Train a Low-Rank Correction beside Frozen Weights](ch12/06-lora-sft.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch12/06-lora-sft.ipynb) |
| 12.3 | Day 5, Lab 07 | [Read the Product from the Hidden State](ch12/07-classifier-heads.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch12/07-classifier-heads.ipynb) |
| 12.4 | Day 5, Lab 08 | [Judge Every Route on Later Complaints](ch12/08-evaluate-routes.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch12/08-evaluate-routes.ipynb) |
| 12.5 | Day 5, Lab 09 | [Teach a Preference between Two Answers](ch12/09-preference-dpo.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch12/09-preference-dpo.ipynb) |

**[Chapter 13. Retrieval-Augmented Generation](ch13/README.md)**

| Section | Lab | Notebook | Run |
|---|---|---|---|
| 13.1 | Day 6, Lab 01 | [Can the reply to a customer be defended?](ch13/01-customer-questions.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch13/01-customer-questions.ipynb) |
| 13.2 | Day 6, Lab 02 | [Finding the rules that a question needs](ch13/02-dense-retrieval.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch13/02-dense-retrieval.ipynb) |

### Part V. Knowledge Representation, Verification and Testing

**[Chapter 14. Ontologies and Structured Information Extraction](ch14/README.md)**

| Section | Lab | Notebook | Run |
|---|---|---|---|
| 14.1 | Day 6, Lab 03 | [Recording a rule with its condition and its source](ch14/03-extraction-schema.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch14/03-extraction-schema.ipynb) |
| 14.2 | Day 6, Lab 04 | [Improving an extraction prompt by discovery](ch14/04-prompt-discovery.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch14/04-prompt-discovery.ipynb) |
| 14.3 | Day 6, Lab 05 | [Reviewing extracted rules before they are used](ch14/05-statement-review.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch14/05-statement-review.ipynb) |

**[Chapter 15. Knowledge Graph Construction and Retrieval](ch15/README.md)**

| Section | Lab | Notebook | Run |
|---|---|---|---|
| 15.1 | Day 6, Lab 06 | [Building a graph of bank rules that remembers its sources](ch15/06-building-the-graph.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch15/06-building-the-graph.ipynb) |
| 15.2 | Day 6, Lab 07 | [Finding the rules for a dispute: similar words or linked rules?](ch15/07-retrieval-comparison.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch15/07-retrieval-comparison.ipynb) |

**[Chapter 16. Logical Verification of Claims](ch16/README.md)**

| Section | Lab | Notebook | Run |
|---|---|---|---|
| 16.8–16.10 | Day 6, Lab 08 | [Checking a debit card reply with a rule solver](ch16/08-answer-verification.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch16/08-answer-verification.ipynb) |

**[Chapter 17. Geometric Memory and Calibration](ch17/README.md)**

| Section | Lab | Notebook | Run |
|---|---|---|---|
| 17.9–17.12 | Day 6, Lab 09 | [What a geometric memory learns about a liability limit](ch17/09-geometric-memory.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch17/09-geometric-memory.ipynb) |

**[Chapter 18. Experimental Design and Adversarial Testing](ch18/README.md)**

| Section | Lab | Notebook | Run |
|---|---|---|---|
| 18.1 | Day 7, Lab 01 | [Generating Test Questions from a Graph](ch18/01-test-scenarios.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch18/01-test-scenarios.ipynb) |
| 18.2 | Day 7, Lab 02 | [Designing and Writing Question Variants](ch18/02-experimental-design.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch18/02-experimental-design.ipynb) |
| 18.3 | Day 7, Lab 03 | [Testing a Dense Retrieval System and Locating Failures](ch18/03-failure-analysis.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch18/03-failure-analysis.ipynb) |
| 18.4 | Day 7, Lab 04 | [Adversarial Testing with Matched Controls](ch18/04-adversarial-testing.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch18/04-adversarial-testing.ipynb) |

### Part VI. Governed Agents

**[Chapter 19. The Discovery Loop for Governed Agents](ch19/README.md)**

| Section | Lab | Notebook | Run |
|---|---|---|---|
| 19.1 | Day 7, Lab 05 | [The Champion and the Recipe](ch19/05-champion-and-recipe.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch19/05-champion-and-recipe.ipynb) |
| 19.2 | Day 7, Lab 06 | [From Policy Text to Rules the Search Must Obey](ch19/06-policy-graph-and-rules.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch19/06-policy-graph-and-rules.ipynb) |
| 19.3 | Day 7, Lab 07 | [One Round of the Search Loop](ch19/07-one-round-of-the-loop.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch19/07-one-round-of-the-loop.ipynb) |
| 19.4 | Day 7, Lab 08 | [A Language Model as the Proposer](ch19/08-qwen4-proposer.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch19/08-qwen4-proposer.ipynb) |
| 19.5 | Day 7, Lab 09 | [Bayesian Optimization of the Credit Recipe](ch19/09-bayesian-optimization.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch19/09-bayesian-optimization.ipynb) |

**[Chapter 20. Independent Evaluation and Authorization of Actions](ch20/README.md)**

| Section | Lab | Notebook | Run |
|---|---|---|---|
| 20.1 | Day 7, Lab 10 | [What Domain Knowledge Adds to a Search](ch20/10-what-the-model-adds.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch20/10-what-the-model-adds.ipynb) |
| 20.2 | Day 7, Lab 11 | [Confirm a Credit Model and Authorize Its Launch](ch20/11-confirm-and-launch.ipynb) | [Open in Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/book/ch20/11-confirm-and-launch.ipynb) |

## Checks and corrections

The [book workflow](../.github/workflows/book.yml) runs every notebook from the first cell to the last on Linux x86-64 with Python 3.13. The [catalog](catalog.json) holds the title, summary, scope and MoDeVa functions of each lab. Please report a problem through [GitHub Issues](https://github.com/knowlytix/modeva-core/issues).
