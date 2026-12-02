import torch
from functools import cache


@cache
def get_device():
    return torch.device("cuda" if torch.cuda.is_available() else "cpu")
