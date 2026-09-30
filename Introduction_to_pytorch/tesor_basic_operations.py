import torch

def main():

    # Create first tensor with 3 features
    x = torch.tensor([12,7,8])
    # Create 4 random examples with 3 features each
    x = torch.rand(4,3)

    # Extract the second column 
    second_column = x[:,1]
    print(second_column)
    for i in range(4):
        print(x.mean(dim=1)[i])

    # Move the tensor to the selected device
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    x = x.to(device)


if __name__ == "__main__":
    main()


