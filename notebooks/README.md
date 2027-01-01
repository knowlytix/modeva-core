# MoDeVa Core notebooks

Nineteen short tutorials on explaining models, making decisions and tracing evidence. Each one introduces a concept, works through a small synthetic example, states the limits of the method and ends with an exercise. They run on a CPU without an account, an API key or a model download.

Begin with the introduction, which uses all three packages on one problem. The other notebooks can be read in any order. The [API reference](https://knowlytix.ai/docs/) describes the parameters, results and limits of each documented function and class.

## Introduction

<!-- notebooks:core -->
| Notebook | Topic | Open |
|---|---|---|
| Getting Started with MoDeVa Core | Explain a score, choose an action by its cost and trace the evidence behind an answer. | [Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/notebooks/Getting_Started.ipynb) · [GitHub](https://github.com/knowlytix/modeva-core/blob/main/notebooks/Getting_Started.ipynb) |
<!-- /notebooks:core -->

## GBDT for interpretable boosted trees

Fit boosted trees that can be read as main effects and interactions, constrain them, and check them. See the [GBDT reference](https://knowlytix.ai/docs/gbdt/).

<!-- notebooks:gbdt -->
| Notebook | Topic | Open |
|---|---|---|
| Interpretable Gradient Boosting | Rewrite a boosted tree ensemble as an exact sum of main effects and two-way interactions. | [Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/notebooks/gbdt/interpretable-boosting.ipynb) · [GitHub](https://github.com/knowlytix/modeva-core/blob/main/notebooks/gbdt/interpretable-boosting.ipynb) |
| Selecting Pairwise Interactions | Rank feature pairs by variance share, keep the strong ones and refit a smaller model. | [Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/notebooks/gbdt/interaction-selection.ipynb) · [GitHub](https://github.com/knowlytix/modeva-core/blob/main/notebooks/gbdt/interaction-selection.ipynb) |
| Monotonic Models and Certificates | Constrain the direction of a feature and prove that the whole fitted score follows it. | [Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/notebooks/gbdt/monotonicity.ipynb) · [GitHub](https://github.com/knowlytix/modeva-core/blob/main/notebooks/gbdt/monotonicity.ipynb) |
| Explaining a Score by Reference Contrast | Split the gap between one case and a chosen reference group into exact feature contributions. | [Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/notebooks/gbdt/reference-contrasts.ipynb) · [GitHub](https://github.com/knowlytix/modeva-core/blob/main/notebooks/gbdt/reference-contrasts.ipynb) |
| Mixtures of Interpretable Experts | Blend several boosted models with a transparent gate when groups of cases behave differently. | [Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/notebooks/gbdt/mixture-of-experts.ipynb) · [GitHub](https://github.com/knowlytix/modeva-core/blob/main/notebooks/gbdt/mixture-of-experts.ipynb) |
| Diagnostics for Boosted Models | Check calibration, effect sizes, single-case profiles and out-of-range inputs of a fitted classifier. | [Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/notebooks/gbdt/model-diagnostics.ipynb) · [GitHub](https://github.com/knowlytix/modeva-core/blob/main/notebooks/gbdt/model-diagnostics.ipynb) |
<!-- /notebooks:gbdt -->

## TFM for tabular models and decisions

Choose the context of a tabular model, find where it is weak, and turn its probabilities into decisions. See the [TFM reference](https://knowlytix.ai/docs/tfm/).

<!-- notebooks:tfm -->
| Notebook | Topic | Open |
|---|---|---|
| Choosing the Context of an In-Context Model | Draw random and class-stratified contexts, and measure how much predictions depend on the draw. | [Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/notebooks/tfm/context-selection.ipynb) · [GitHub](https://github.com/knowlytix/modeva-core/blob/main/notebooks/tfm/context-selection.ipynb) |
| Searching for a Context with Random Blocks | Search for a fixed-size context by random restarts and block exchanges, then check the gain on unseen rows. | [Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/notebooks/tfm/random-blocks.ipynb) · [GitHub](https://github.com/knowlytix/modeva-core/blob/main/notebooks/tfm/random-blocks.ipynb) |
| Functional ANOVA: Main Effects and Interactions | Decompose a fitted regression into an intercept, main effects and two-way interactions that add up exactly. | [Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/notebooks/tfm/functional-anova.ipynb) · [GitHub](https://github.com/knowlytix/modeva-core/blob/main/notebooks/tfm/functional-anova.ipynb) |
| Finding Where a Model Is Weak | Locate a region of large, uncertain errors in a fitted model and confirm it on new data. | [Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/notebooks/tfm/weakness-detection.ipynb) · [GitHub](https://github.com/knowlytix/modeva-core/blob/main/notebooks/tfm/weakness-detection.ipynb) |
| Detecting and Correcting Distribution Shift | Measure covariate shift, correct a changed event rate and calibrate alarms for repeated checks. | [Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/notebooks/tfm/distribution-shift.ipynb) · [GitHub](https://github.com/knowlytix/modeva-core/blob/main/notebooks/tfm/distribution-shift.ipynb) |
| From Probabilities to Decisions | Turn predicted probabilities into actions, price the errors and compare two models on the same cases. | [Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/notebooks/tfm/decision-policies.ipynb) · [GitHub](https://github.com/knowlytix/modeva-core/blob/main/notebooks/tfm/decision-policies.ipynb) |
<!-- /notebooks:tfm -->

## GMS for graphs, memory and evidence

Build a graph from sources, trace its statements, and verify answers against it. See the [GMS reference](https://knowlytix.ai/docs/gms/).

<!-- notebooks:gms -->
| Notebook | Topic | Open |
|---|---|---|
| Building a Graph from Written Statements | Turn written statements into a graph, review them and select the facts that may be used. | [Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/notebooks/gms/graph-construction.ipynb) · [GitHub](https://github.com/knowlytix/modeva-core/blob/main/notebooks/gms/graph-construction.ipynb) |
| Tracing an Answer to Its Source | Follow a two-step answer to its source sentences and separate retrieval errors from citation errors. | [Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/notebooks/gms/provenance.ipynb) · [GitHub](https://github.com/knowlytix/modeva-core/blob/main/notebooks/gms/provenance.ipynb) |
| Storing Facts as Positions on a Sphere | Train a small geometric memory, measure distances between facts and read a score together with its source. | [Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/notebooks/gms/geometric-memory.ipynb) · [GitHub](https://github.com/knowlytix/modeva-core/blob/main/notebooks/gms/geometric-memory.ipynb) |
| Choosing and Testing a Plausibility Threshold | Turn a distance into a decision, choose its threshold and measure the error rates on separate facts. | [Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/notebooks/gms/calibration.ipynb) · [GitHub](https://github.com/knowlytix/modeva-core/blob/main/notebooks/gms/calibration.ipynb) |
| Checking Answers Against Written Rules | Write two fee rules in a formal language and use a solver to check an amount, its conditions and its citation. | [Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/notebooks/gms/answer-verification.ipynb) · [GitHub](https://github.com/knowlytix/modeva-core/blob/main/notebooks/gms/answer-verification.ipynb) |
| Generating Question Variants for a Controlled Test | Derive questions from a graph, vary their wording by design and compare matched answers. | [Colab](https://colab.research.google.com/github/knowlytix/modeva-core/blob/main/notebooks/gms/test-generation.ipynb) · [GitHub](https://github.com/knowlytix/modeva-core/blob/main/notebooks/gms/test-generation.ipynb) |
<!-- /notebooks:gms -->

## Running the notebooks

**In Colab**, choose a Colab link above and run the cells in order. The setup cell installs MoDeVa Core 0.1.0. If Colab asks for a restart after the installation, restart the session and continue with the next cell.

**On your own computer**, use CPython 3.12 or 3.13 on a [supported platform](../docs/installation.md#platform). The following commands use a Linux shell.

```bash
git clone --depth 1 https://github.com/knowlytix/modeva-core.git
cd modeva-core
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install jupyterlab
jupyter lab notebooks
```

The [notebook workflow](../.github/workflows/notebooks.yml) runs every notebook on Linux x86-64 with Python 3.12 and 3.13. Please report a problem through [GitHub Issues](https://github.com/knowlytix/modeva-core/issues).
