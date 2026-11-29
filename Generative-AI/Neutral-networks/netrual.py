import torch.nn as nn
model = nn.Sequential(
    nn.Linear(10, 32), nn.ReLU(),
    nn.Dropout(0.2),
    nn.Linear(32, 3)          # 3 classes
)
loss_fn = nn.CrossEntropyLoss()