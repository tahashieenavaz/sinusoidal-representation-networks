import torch
from .siren_block import SirenBlock


class Siren(torch.nn.Module):
    def __init__(self, dimension: int, depth: int):
        super().__init__()
        dim = dimension
        self.alpha = SirenBlock(2, dim, first=True)
        self.blocks = torch.nn.Sequential(*[SirenBlock(dim, dim) for _ in range(depth)])
        self.beta = torch.nn.Sequential(
            torch.nn.LayerNorm(dim), torch.nn.Linear(dim, 3), torch.nn.Sigmoid()
        )

    def forward(self, x):
        return self.beta(self.blocks(self.alpha(x)))
