import random
import torch
import math


class SirenBlock(torch.nn.Module):
    def __init__(self, input_dimension, output_dimension, omega=30.0, first=False):
        super().__init__()
        self.activation = random.choice([torch.sin, torch.cos])
        self.linear = torch.nn.Linear(input_dimension, output_dimension)
        self.normalization = (
            torch.nn.Identity() if first else torch.nn.LayerNorm(input_dimension)
        )
        self.omega = torch.nn.Parameter(torch.tensor(omega))
        bound = 1 / input_dimension if first else math.sqrt(6 / input_dimension) / omega
        torch.nn.init.uniform_(self.linear.weight, -bound, bound)
        torch.nn.init.uniform_(self.linear.bias, -bound, bound)

    def forward(self, x):
        return self.activation(self.omega * self.linear(self.normalization(x)))
