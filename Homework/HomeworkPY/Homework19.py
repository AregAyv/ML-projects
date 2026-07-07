import torch
import torch.nn as nn
import torch.optim as optim
from torchvision import datasets, transforms
from torch.utils.data import DataLoader, random_split
from sklearn.metrics import classification_report, accuracy_score
import numpy as np
import matplotlib.pyplot as plt


transform = transforms.Compose([
    transforms.ToTensor(),                       
    transforms.Normalize(mean=[0.5, 0.5, 0.5],   
                         std=[0.5, 0.5, 0.5])
])
train_data = datasets.SVHN(root='./data', split='train', download=True, transform=transform)
test_data = datasets.SVHN(root='./data', split='test', download=True, transform=transform)

train_load = DataLoader(train_data, batch_size=64, shuffle=True)
test_load = DataLoader(test_data, batch_size=64, shuffle=False)
class SVHNreg (nn.Module):
    def __init__(self):
        super(SVHNreg, self).__init__()
        
        self.conv1 = nn.Conv2d(in_channels=3, out_channels=32, kernel_size=3, padding=1)
        self.pool1 = nn.MaxPool2d(kernel_size=2, stride=2)
        self.bn1   = nn.BatchNorm2d(32)

        self.conv2 = nn.Conv2d(in_channels=32, out_channels=64, kernel_size=3, padding=1)
        self.pool2 = nn.MaxPool2d(kernel_size=2, stride=2)
        self.bn2   = nn.BatchNorm2d(64)

        self.flatten = nn.Flatten()

        self.hidden1 = nn.Linear(64 * 8 * 8, 1024)
        self.relu1 = nn.ReLU()
        self.dropout1 = nn.Dropout(0.2)

        self.hidden2 = nn.Linear(1024, 256)
        self.relu2 = nn.ReLU()
        self.dropout2 = nn.Dropout(0.2)

        self.hidden3 = nn.Linear(256, 64)
        self.softmax = nn.Softmax()
        self.dropout3 = nn.Dropout(0.2)

        self.output = nn.Linear(64, 10)



    def forward(self, x):
        x = self.conv1(x)
        x = self.pool1(x)
        x = self.bn1(x)

        x = self.conv2(x)
        x = self.pool2(x)
        x = self.bn2(x)

        x = self.flatten(x)

        x = self.hidden1(x)
        x = self.relu1(x)
        x = self.dropout1(x)
        
        x = self.hidden2(x)
        x = self.relu2(x)
        x = self.dropout2(x)

        x = self.hidden3(x)
        x = self.softmax(x)

        x = self.output(x)
        
        return x

model = SVHNreg()

criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(model.parameters(), lr=0.001, weight_decay=1e-4)

epochs = 5 

print("Starting training on Fashion-MNIST...")
for epoch in range(epochs):
    model.train()
    running_loss = 0.0 
    correct = 0
    total = 0

    for images, label in train_load:
        prediction = model(images)
        loss = criterion(prediction, label)

        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
        running_loss += loss.item()

        _, predicted = torch.max(prediction, 1)   
        total += label.size(0)                    
        correct += (predicted == label).sum().item()  

    avg_loss = running_loss / len(train_load)
    accuracy = 100 * correct / total
    print(f'Epoch [{epoch+1}/{epochs}] | Loss: {avg_loss:.4f} | Accuracy: {accuracy:.2f}%"')

model.eval()

misclassified_images = []
misclassified_true   = []
misclassified_pred   = []

with torch.no_grad():
    for images, labels in test_load:
        outputs = model(images)
        _, predicted = torch.max(outputs, 1)

        wrong_mask = (predicted != labels)
        wrong_images = images[wrong_mask]
        wrong_true   = labels[wrong_mask]
        wrong_pred   = predicted[wrong_mask]

        misclassified_images.append(wrong_images)
        misclassified_true.append(wrong_true)
        misclassified_pred.append(wrong_pred)

        if len(misclassified_images) >= 5:
            break



misclassified_images = torch.cat(misclassified_images)[:5]
misclassified_true = torch.cat(misclassified_true)[:5]
misclassified_pred = torch.cat(misclassified_pred)[:5]

class_names = ['0','1','2','3','4','5','6','7','8','9']

fig, axes = plt.subplots(1, 5, figsize=(15, 3))
for i in range(5):
    img = misclassified_images[i]
    img = img.permute(1, 2, 0).numpy()   
    img = img.clip(0, 1)                 

    axes[i].imshow(img)
    axes[i].set_title(
        f"True: {class_names[misclassified_true[i]]}\n"
        f"Pred: {class_names[misclassified_pred[i]]}",
        color='red'
    )
    axes[i].axis('off')

plt.suptitle('Misclassified SVHN Images', fontsize=14)
plt.tight_layout()
plt.show()