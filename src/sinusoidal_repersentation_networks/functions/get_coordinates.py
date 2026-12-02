import torch
from .get_device import get_device


def get_coordinates(w: int, h: int) -> torch.Tensor:
    xx = torch.linspace(-1, 1, w, device=get_device())
    yy = torch.linspace(-1, 1, h, device=get_device())
    y, x = torch.meshgrid([yy, xx], indexing="ij")
    return torch.stack([x, y], dim=-1).reshape(-1, 2)
