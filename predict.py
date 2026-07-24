import torch
import torch.nn.functional as F
from PIL import Image
from torchvision import models, transforms


# ImageNet transform
transform = transforms.Compose([
    transforms.Resize(256),
    transforms.CenterCrop(224),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])


# Load ResNet model
model = models.resnet18(
    weights=models.ResNet18_Weights.DEFAULT
)

model.eval()


# Labels
labels = models.ResNet18_Weights.DEFAULT.meta["categories"]


def predict_resnet(image, top_k=5):

    image = image.convert("RGB")

    img = transform(image)
    img = img.unsqueeze(0)


    with torch.no_grad():

        output = model(img)

        probs = F.softmax(output, dim=1)


    top_probs, top_indexes = torch.topk(probs, top_k)


    result = []

    for prob, index in zip(top_probs[0], top_indexes[0]):
        result.append(
            (
                labels[index],
                float(prob)
            )
        )

    return result