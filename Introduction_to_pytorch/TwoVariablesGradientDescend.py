import torch


def main():

    x = torch.tensor([3.0,-4.0], requires_grad=True)
    learning_rate = 0.01
    optimizer = torch.optim.SGD([x], lr=learning_rate)

    for i in range(200):
        optimizer.zero_grad()
        value = 2*(x[0]-4)**2+3*(x[1]+5)**2
        value.backward()
        if torch.linalg.vector_norm(x.grad).item() < 1e-4: #check on the norm of the gradient 
            #since the tensor has multi dimension and cannot return a scalar
            print("Minimum reached")
            break
        optimizer.step()
        print(value.item())
        print(x)
        
    return 



if __name__ == "__main__":
    main()