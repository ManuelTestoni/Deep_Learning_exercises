import torch

x = torch.tensor([[1., 2., 3.], [4., 5., 6.]])
print(x[0, 1]) # tensor(2.)
print(x[:, 1]) # tensor([2., 5.])
print(x + 10) # element-wise addition
print(x * 2) # element-wise multiplication
print(x.mean()) # tensor(3.5000)
print(x.reshape(3, 2).shape)