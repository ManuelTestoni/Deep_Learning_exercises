import torch 

def main():

    x = torch.tensor([-6.0], requires_grad=True) #starting point 
    learning_rate = 0.01 # alpha parameter for the learning rate
    optimizer = torch.optim.SGD([x], lr=learning_rate)

    for i in range(200):
        optimizer.zero_grad() # freeing the gradient
        value = 3*x.pow(2)+2*x-1 # computing the function
        value.backward() # computing the derivate
        derivative = x.grad.item() #since we cannot use backward() two times in a cycle i will use this.
        if abs(derivative) <= 1e-4: # check whether the derivative is close to zero
            return print("minimum reached")
        optimizer.step() #performing optimization with SGD
        print(value.item())
        print(x.grad.item())

        


if __name__ == "__main__":
    main()
