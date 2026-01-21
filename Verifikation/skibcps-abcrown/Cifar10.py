import torch
import torch.nn as nn

class Cifar10(nn.Module):
    def __init__(self):
        super(Cifar10, self).__init__()
        
        self.features = nn.Sequential(
            # Input: (Batch, 3, 32, 32)
            nn.Conv2d(3, 32, kernel_size=3, padding=1), # -> (Batch, 32, 32, 32)
            nn.BatchNorm2d(32),
            nn.ReLU(),
            nn.AvgPool2d(2, 2), # -> (Batch, 32, 16, 16)
            
            # Input: (Batch, 32, 16, 16)
            nn.Conv2d(32, 64, kernel_size=3, padding=1), # -> (Batch, 64, 16, 16)
            nn.BatchNorm2d(64),
            nn.ReLU(),
            nn.AvgPool2d(2, 2)  # -> (Batch, 64, 8, 8)
        )
        
        self.classifier = nn.Sequential(
            nn.Flatten(),

            nn.Linear(64 * 8 * 8, 64),
            nn.ReLU(),
            nn.Dropout(p=0.5),

            nn.Linear(64, 32),
            nn.ReLU(),
            nn.Dropout(p=0.5),

            nn.Linear(32, 10) # 10 output classes
        )

    def forward(self, x):
        x = self.features(x)
        x = self.classifier(x)
        return x