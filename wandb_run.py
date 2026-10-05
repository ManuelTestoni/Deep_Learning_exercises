import wandb
import torch

config = {"learning_rate": 0.001, "steps": 20, "start_x": 4.0}

with wandb.init(project="my-test-project", config=config) as run:
    x = torch.tensor([run.config.start_x], dtype=torch.float32, requires_grad=True)
    optimizer = torch.optim.SGD([x], lr=run.config.learning_rate)
    for step in range(run.config.steps):
        optimizer.zero_grad()
        value = 3 * x.pow(2) + 2 * x - 1
        value.backward()
        run.log({"step": step, "x": x.item(), "objective_value": value.item()})
        optimizer.step()
