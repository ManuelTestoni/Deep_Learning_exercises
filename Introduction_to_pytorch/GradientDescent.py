import torch

def main():

    x = torch.tensor([4.0]) # we use 4 as a starting point for x to perform our optimization
    learning_rate = 0.01 # alpha parameter set to 0.01

    for step in range(20):
        f = 3*x.pow(2)+2*x-1 #computing a standard function
        derivative = 6*x+2 #computing its derivative by hand
        x = x-(learning_rate*derivative) # performing gradient step
        print(f"function", f)
        print(f"optimized function", x)



if __name__ == "__main__":
    main()