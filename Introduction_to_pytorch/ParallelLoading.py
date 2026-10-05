import torch
from torch.utils.data import TensorDataset
from torch.utils.data import DataLoader


#Create a Dataset of 20 equally spaced values from -3 to 3.
#Each sample returns x and f(x) = 3X + 2x - 1. 
# Create a DataLoader with batch_size=4 and shuffle=True. 
# Print the first batch for two complete iterations over the loader.
# Questions: is the order always the same? Is the batch shape what we expect?

def main():

    x = torch.linspace(-3, 3, 20)
    dataset = TensorDataset(x, 3*x**2+2*x-1)
    loader = DataLoader(dataset, batch_size=4, shuffle=True, num_workers=0) #We can increase the number of workers to 2 or more to see the effect of parallel loading.

    for i in range(2):
        print(f"Iteration {i+1}:")
        for batch in loader:
            print(batch)
        print("\n")        

    return 

if __name__ == "__main__":
    main()


# Answer: No it's not always the same since we added shuffle=True
# The batch shape is what we expect, which is (4,) for each batch since we set batch_size=4.