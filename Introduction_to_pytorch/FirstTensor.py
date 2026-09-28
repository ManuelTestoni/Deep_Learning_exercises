import torch

scalar = torch.tensor(3.0)
vector = torch.tensor([1.0, 2.0, 3.0])
matrix = torch.tensor([[1.0, 2.0], [3.0, 4.0]])
random = torch.randn(3, 2) # Gaussian random values
zeros = torch.zeros(2, 3)
print(matrix.shape) # torch.Size([2, 2])
print(matrix.dtype) # torch.float32