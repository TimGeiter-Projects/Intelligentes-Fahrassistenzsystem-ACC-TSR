import os
import torch
from PIL import Image
import torchvision.transforms as transforms


def load_tsr_data(args):
    root_dir = "/home/skibcps_benjamin/acc-2-projekt/Training/TrainingTSR/Final_Training"

    images = []
    labels = []
    count = 0

    max_images = args.end

    transform = transforms.Compose([
        transforms.Resize((32, 32)),
        transforms.ToTensor() 
    ])

    classes = sorted([d for d in os.listdir(root_dir) if os.path.isdir(os.path.join(root_dir, d))])

    for class_id in classes:
        class_path = os.path.join(root_dir, class_id)
        label = int(class_id)

        for filename in os.listdir(class_path):
            if filename.lower().endswith(('.ppm', '.png', '.jpg')):
                img_path = os.path.join(class_path, filename)
                
                img = Image.open(img_path).convert('RGB')
                img_tensor = transform(img)
                
                images.append(img_tensor)
                labels.append(label)
                
                count += 1
                break

        if count >= max_images:
            break

    x = torch.stack(images)
    y = torch.tensor(labels).long()

    eps = args.epsilon

    data_max = torch.clamp(x + eps, 0.0, 1.0)
    data_min = torch.clamp(x - eps, 0.0, 1.0)

    print(f"Dataloader: {len(images)} Bilder aus {root_dir} geladen.")

    return x, y, data_max, data_min, eps