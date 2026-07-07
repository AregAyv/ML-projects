import torch 
import torch.nn as nn 
from torchvision import datasets, transforms
from torch.utils.data import DataLoader, random_split
import torch.nn.functional as F
import torchvision.models as models
import torch.optim as optim
import time
from torchinfo import summary



import numpy as np

transform244 =  transforms.Compose([
    transforms.Lambda(lambda img: img.convert("RGB")),
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
     transforms.Normalize(
        mean=[0.485, 0.456, 0.406],  
        std=[0.229, 0.224, 0.225]    
    )
])



transform299 = transforms.Compose([
    transforms.Lambda(lambda img: img.convert("RGB")), 
    transforms.Resize((299, 299)),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],  
        std=[0.229, 0.224, 0.225]    
    )
])


data224 = datasets.Caltech101(root='./data', download=True, transform=transform244)
data299 = datasets.Caltech101(root='./data', download=True, transform=transform299)

train_size = int(0.8 * len(data224))
test_size = len(data224) - train_size

train_dataset224, test_dataset224 = random_split(
    data224,
    [train_size, test_size],
    generator=torch.Generator().manual_seed(42) 
)

train_dataset299, test_dataset299 = random_split(
    data299,
    [train_size, test_size],
    generator=torch.Generator().manual_seed(42) 
)



train_loader224 = DataLoader(train_dataset224, batch_size=128, shuffle=True)
test_loader224 = DataLoader(train_dataset224, batch_size=128, shuffle=False)

train_loader299 = DataLoader(train_dataset299, batch_size=128, shuffle=True)
test_loader299 = DataLoader(train_dataset299, batch_size=128, shuffle=False)
class CaltechFCN (nn.Module):
    def __init__(self, *args, numclasses=101):
        super(CaltechFCN, self).__init__()

        self.flatten = nn.Flatten()

        self.hidden1 = nn.Linear(224 * 224 * 3, 8192)
        self.relu1 = nn.ReLU()
        self.dropout1 = nn.Dropout(0.2)

        self.hidden2 = nn.Linear(8192, 2048)
        self.relu2 = nn.ReLU()
        self.dropout2 = nn.Dropout(0.2)

        self.hidden3 = nn.Linear(2048, 512)
        self.softmax = nn.Softmax()

        self.output = nn.Linear(512, 101)
    
    def forward(self, x):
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

modelFCN = CaltechFCN()
class LeNet(nn.Module):

    def __init__(self, num_classes=101):
        super(LeNet, self).__init__()
        self.conv1 = nn.Conv2d(3, 6, kernel_size=5, )
        self.pool1 = nn.MaxPool2d(kernel_size=2, stride=2)

        self.conv2 = nn.Conv2d(6, 16, kernel_size=5)
        self.pool2 = nn.MaxPool2d(kernel_size=2, stride=2)
        
        self.flatten = nn.Flatten()
        
        self.fc1   = nn.Linear(16*53*53, 120)
        self.fc2   = nn.Linear(120, 84)
        self.fc3   = nn.Linear(84, 101)

    def forward(self, x):
     
        x = self.pool1(torch.relu(self.conv1(x)))
        x = self.pool2(torch.relu(self.conv2(x)))

        x = self.flatten(x)

        x = F.relu(self.fc1(x))
        x = F.relu(self.fc2(x))
        x = self.fc3(x)
        return x
AlexNet = models.alexnet(weights=models.AlexNet_Weights.IMAGENET1K_V1)
AlexNet.eval()

for param in AlexNet.features.parameters():
    param.requires_grad = False

AlexNet.classifier[6] = nn.Linear(4096, 101)
vg16 = models.vgg16(weights=models.VGG16_Weights.IMAGENET1K_V1)
vg16.eval()

for param in vg16.features.parameters():
    param.requires_grad = False

vg16.classifier[6] = nn.Linear(4096, 101)
resnet = models.resnet18(weights=models.ResNet18_Weights.IMAGENET1K_V1)
resnet.eval()

resnet.fc = nn.Linear(resnet.fc.in_features, 101)
#input 299

inception = models.inception_v3(
    weights=models.Inception_V3_Weights.IMAGENET1K_V1)
inception.eval()

inception.fc = nn.Linear(inception.fc.in_features, 101)
inception.AuxLogits.fc = nn.Linear(768, 101)
mobilenet = models.mobilenet_v2(weights=models.MobileNet_V2_Weights.IMAGENET1K_V1)
mobilenet.eval()

mobilenet.classifier[1] = nn.Linear(mobilenet.last_channel, 101)
efficientnet = models.efficientnet_b0(weights=models.EfficientNet_B0_Weights.IMAGENET1K_V1)
efficientnet.eval()

efficientnet.classifier[1] = nn.Linear(efficientnet.classifier[1].in_features, 101)
def test_model (model_name, model, train_dataloader, test_dataloader):
    

    print(f'---------------Train-Test for {model_name}---------------')


    trainable_params = sum(p.numel() for p in model.parameters() if p.requires_grad)
    total_params     = sum(p.numel() for p in model.parameters())
    print(f'  Total parameters        : {total_params:>12,}')
    print(f'  Trainable parameters    : {trainable_params:>12,}')

    criterion = nn.CrossEntropyLoss()
    optimizer = optim.Adam(model.parameters(), lr=0.001, weight_decay=1e-4)

    epochs = 3
    epoch_times = []

    for epoch in range(epochs):
        model.train()
        running_train_loss = 0.0
        epoch_start = time.time()


        for images, labels in train_dataloader:
            optimizer.zero_grad()
            predictions = model(images)

            loss = criterion(predictions, labels)
            loss.backward()
            optimizer.step()
            running_train_loss += loss.item()
        
        epoch_time   = time.time() - epoch_start
        epoch_times.append(round(epoch_time, 2))
        
        avg_train_loss = running_train_loss / len(train_dataloader)
        print(f'Epoch [{epoch}/{epochs}]')
        print(f'Loss: {avg_train_loss:.4f}')
        print(f'Time: {epoch_time:.2f}s')
               
        
    model.eval()
    correct_val = 0
    total_val   = 0

    with torch.no_grad():
        for images, labels in test_dataloader:
            outputs = model(images)
            _, predicted_classes = torch.max(outputs, 1)
            correct_val += (predicted_classes == labels).sum().item()
            total_val   += labels.size(0)

    val_accuracy = correct_val / total_val * 100
    print(f"\n  Final Val Accuracy : {val_accuracy:.2f}%")

    return model

        
models = {#'FCN': modelFCN, 
          'AlexNet': AlexNet, 
          'vg16' : vg16, 
          'resnet': resnet, 
          'inception': inception, 
          'mobilenet': mobilenet, 
          'efficientnet': efficientnet}

trained_models = {}

for model_name, model in models.items():
    if(model_name == 'inception'):
        train_loader = train_loader299
        test_loader = test_loader299
    else:
        train_loader = train_loader224
        test_loader = test_loader224  

    
    model = test_model(model_name, model, train_loader, test_loader)
    trained_models[model_name] = model
    
#For FCN i got Total parameters : 1,251,013,733 and training didn't even 
#finish epoch 1 in ~10 min so i desided to skip that model

# ---------------Train-Test for AlexNet---------------
#   Total parameters        :   57,417,637
#   Trainable parameters    :   54,947,941
# Epoch [0/3]
# Loss: 1.2675
# Time: 38.37s
# Epoch [1/3]
# Loss: 0.4275
# Time: 38.54s
# Epoch [2/3]
# Loss: 0.2831
# Time: 39.45s

#   Final Val Accuracy : 97.13%

# ---------------Train-Test for vg16---------------
#   Total parameters        :  134,674,341
#   Trainable parameters    :  119,959,653
# Epoch [0/3]
# Loss: 1.2504
# Time: 1000.16s
# Epoch [1/3]
# Loss: 0.3449
# Time: 507.98s
# Epoch [2/3]
# Loss: 0.2742
# ...
#   Final Val Accuracy : 98.60%