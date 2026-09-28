import torch
import torchvision

print(torch.__version__)
print(torchvision.__version__)
print(torch.rand(2, 3))
if torch.accelerator.is_available():
    device = torch.accelerator.current_accelerator()
else:
    device = torch.device("cpu")

print(device)