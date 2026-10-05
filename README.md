# Deep_Learning_exercises
This repo will host all of my deep learning exercises.

## Weights & Biases example

[`wandb_run.py`](./wandb_run.py) demonstrates how to track a simple
gradient-descent optimization with PyTorch and Weights & Biases. The script
optimizes the function `3x² + 2x - 1` and logs the value of `x` and the
objective at every step.

Install the required packages and run the example with:

```bash
pip install torch wandb
python wandb_run.py
```

W&B runs are configured to work offline in the local environment. Generated
run data is stored in `wandb/` and is excluded from version control.
