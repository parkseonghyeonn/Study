# patch_torchvision.py
import torchvision
import types

if not hasattr(torchvision.transforms, 'functional_tensor'):
    torchvision.transforms.functional_tensor = types.SimpleNamespace()
    from torchvision.transforms import functional as F
    torchvision.transforms.functional_tensor.rgb_to_grayscale = F.rgb_to_grayscale

print("torchvision 패치 완료 (functional_tensor 대체 생성됨)")
