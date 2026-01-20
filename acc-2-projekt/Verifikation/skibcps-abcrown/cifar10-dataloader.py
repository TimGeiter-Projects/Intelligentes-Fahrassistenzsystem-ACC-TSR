from pathlib import Path
import torch
from torchvision import datasets, transforms
from torch.utils.data import DataLoader

def cifar10(args, use_bounds=False):
    eps = args["epsilon"]
    assert eps is not None

    dataset_path = Path("./data")

    BATCH = 10000           # size of CIFAR-10 test set

    mean = torch.tensor([0.5, 0.5, 0.5])
    std = torch.tensor([0.5, 0.5, 0.5])
    
    transform = transforms.Compose([
        transforms.ToTensor(),
        transforms.Normalize(mean=mean, std=std)
    ])

    testset = datasets.CIFAR10(
        root="./data", train=False, download=True, transform=transform
    )

    testloader = torch.utils.data.DataLoader(
        testset, batch_size=BATCH, shuffle=False, num_workers=2
    )

    x, y = next(iter(testloader))

    if use_bounds:
        absolute_max = torch.reshape((1 - mean) / std, (1, -1, 1, 1))
        absolute_min = torch.reshape((0 - mean) / std, (1, -1, 1, 1))
        new_eps = torch.reshape(eps / std, (1, -1, 1, 1))
        data_max = torch.min(x + new_eps, absolute_max)
        data_min = torch.max(x - new_eps, absolute_min)
        ret_eps = None
    else:
        data_max = torch.reshape((1. - mean) / std, (1, -1, 1, 1))
        data_min = torch.reshape((0. - mean) / std, (1, -1, 1, 1))
        ret_eps = torch.reshape(eps / std, (1, -1, 1, 1))

    print("x shape: ", x.shape)
    print("y shape: ", y.shape)
    print("ret_eps:", ret_eps)
    print("data_max:", data_max)
    print("data_min:", data_min)

    return x, y, data_max, data_min, ret_eps
