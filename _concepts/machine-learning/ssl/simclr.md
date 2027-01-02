---
title: "SimCLR"
permalink: /notes/machine-learning/ssl/simclr/
source_note: "Machine Learning/SSL/SimCLR.md"
updated_at: "2027-01-01"
folder: "Machine Learning/SSL"
---
<!-- Generated concept. Do not edit this copy. -->

# SimCLR (Simple Framework for Contrastive Learning of Visual Representations)

## SimCLR 개요

SimCLR은 대표적인 Contrastive Learning 기반 SSL 방법론이다.

- **No Decoder**: Auto Encoder 계열처럼 디코더를 두지 않는다.
- **No Proxy Task**: Rotation/Jigsaw 같은 휴리스틱 태스크를 쓰지 않는다.
- 대신 **Contrastive Loss** 를 이용해 positive / negative 샘플의 관계만으로 학습한다.

### 핵심 전제

> **Augmentation은 이미지의 semantic 정보를 바꾸지 않는다.**

즉, 같은 이미지에서 파생된 두 개의 augmented view는 "의미적으로 동일한" 샘플로 간주할 수 있다.

### 학습 원리

- 같은 이미지에서 나온 두 augmented view → **Positive pair**
- 다른 이미지에서 나온 모든 view → **Negative pair**
- 학습 목표:
	- Positive 샘플의 임베딩은 **가깝게** 당긴다.
	- Negative 샘플의 임베딩은 **멀게** 민다.

---

## Contribution (논문의 기여 4가지)

1. Data Augmentation의 **조합(composition)** 에 따른 성능 차이를 체계적으로 실험하였다.
2. **Projection Head** 라는 개념을 도입하였다.
3. **InfoNCE Loss** 를 사용한 Contrastive Learning을 SSL에 적용하였다.
4. **큰 배치 사이즈** 와 **긴 학습 epoch** 을 통해 성능을 크게 향상시킬 수 있음을 보였다.

---

## InfoNCE Loss

### 기본 개념

> 전체 비교군(positive + negative) 중에서 **positive sample을 positive로 맞출 확률** 을 최대화한다.

### 동작 방식

1. 하나의 입력 이미지를 서로 다른 augmentation으로 두 번 변환하여 두 개의 임베딩 벡터로 만든다.
2. 배치 크기만큼 쌓였을 때, **같은 원본에서 나온 쌍은 positive**, **다른 원본에서 나온 것은 negative** 로 분류한다.
3. Positive 값은 **높이고**, Negative 값은 **낮추는** 방향으로 학습한다.

직관적으로는 softmax classifier와 동일한 형태를 가지며, temperature $\tau$ 로 분포의 날카로움을 조절한다.

---

## Random Augmentation

### 실험 결과

- **단일 transformation** 만 사용하는 경우에는 성능 향상이 미미하다.
- **여러 augmentation의 조합** 을 사용할 때 큰 성능 향상이 나타난다.
- 그중에서도 **Crop + Color distortion** 조합이 가장 큰 성능 향상을 보였다.

### 왜 Crop + Color의 성능이 가장 좋을까?

> 모델이 **short cut(지름길)** 으로 학습되는 것을 방지하기 때문이다.

- Crop만 쓰면 모델이 색상 히스토그램 같은 저수준 통계만 보고도 같은 이미지를 구분할 수 있어 "꼼수 학습"이 일어난다.
- Color distortion을 추가함으로써 색상 통계를 무너뜨리고, 모델이 **진짜 semantic 구조** 를 학습하도록 강제한다.

### 파이프라인 및 Positive Pair 매칭 (이미지 요약)
- 같은 원본 이미지(예: 고양이)에서 파생된 두 augmented view의 임베딩은 **Pull together**, 다른 이미지(예: 강아지)에서 나온 임베딩은 **Push apart** 하도록 학습한다.
- 배치 크기 $N$에서 두 view `z1`, `z2`를 concat한 `2N × 2N` 유사도 행렬을 만들면, 자기 자신(주대각선)을 제외한 positive pair 위치는 `z1[i] ↔ z2[i]`, `z2[i] ↔ z1[i]` (예: 배치 3 기준 타깃 인덱스 `[3, 4, 5, 0, 1, 2]`)에 해당한다.

---

## Architecture

### Projection Head

- **Non-linear projection head** 가 linear보다 성능이 좋다.
- Projection Head의 **output dimension** 에는 성능이 크게 민감하지 않다.

### h vs g(h) — 어느 쪽을 쓸 것인가?

SSL을 통해 학습했다고 가정했을 때, downstream task에 쓸 representation으로 **projection head 이전의 h를 쓸지, 이후의 g(h)를 쓸지** 가 문제된다.

$$
x \;\xrightarrow{\text{backbone}}\; h \;\xrightarrow{\text{projection head } g}\; g(h) \;\longrightarrow\; \text{InfoNCE Loss}
$$

- **h**: 백본 출력. 더 풍부한 semantic / local 정보를 포함.
- **g(h)**: Non-linear transformation의 결과. Contrastive Loss에 최적화된 공간으로 매핑되면서, 일부 **local 정보가 사라진다**.

> **결론: Downstream task에 사용할 때는 projection head를 떼어내고 h를 사용한다.**

---

## Loss 분석

- InfoNCE 외에도 다른 손실 함수(Margin loss, Logistic loss 등)를 실험적으로 비교하였다.
- 이때 **분류하기 어려운(hard) negative sample에 더 큰 가중치** 가 자연스럽게 적용되는 성질을 가진다.
- 결론적으로 **InfoNCE Loss를 사용하는 것이 SOTA 성능** 을 보인다.

### 배치 사이즈의 영향

- **배치가 커질수록 성능이 좋아진다.**
- 배치가 작을 때는 같은 클래스(semantic)의 이미지가 negative로 처리될 가능성이 있다 (false negative).
- 배치가 커지면 "분명한(clear) negative" 샘플이 더 많이 섞이게 되므로, contrastive 신호가 더 강해진다.

---

## Evaluation

SOTA와의 비교는 아래 세 가지 프로토콜로 진행되었다.

| 평가 방식 | 설명 |
|---|---|
| **Linear Evaluation** | ResNet-50을 SSL로 pre-train한 후 백본을 freeze하고, 위에 linear classifier만 붙여 fine-tuning |
| **Semi-Supervised Learning** | ImageNet의 **1% / 10%** 라벨만 사용하여 fine-tuning |
| **Transfer Learning** | ImageNet으로 pre-train한 뒤, 다양한 downstream 데이터셋에 전이 학습 |

세 프로토콜 모두에서 SimCLR은 기존 SSL 방법론 대비 경쟁력 있는 성능을 보였다.

---

## Conclusion

- SimCLR은 기존 Classic SSL 방법론보다 **성능은 좋지만**, 학습이 **Negative sample에 크게 의존** 한다.
- 결과적으로 **배치 사이즈를 매우 크게** 가져가야 하고, 이 부분에서 **학습 비용(메모리, GPU, 연산)** 이 매우 커진다는 한계가 있다.
- 이러한 한계는 이후 **MoCo, BYOL, SimSiam, Barlow Twins** 등의 방법론이 극복하려 시도하는 지점이다.

---

# 구현 코드 설명

## Method Code 설명

`simclr.forward(y1, y2)` 내부 동작을 단계별로 살펴본다.
여기서 `y1`, `y2` 는 하나의 원본 이미지에 서로 다른 augmentation을 적용한 두 view이다.

### 1) Get embedding

- 백본(ResNet-50) → Projection Head(MLP) 를 거쳐 두 view를 각각 임베딩 `z1`, `z2` 로 매핑한다.
- 즉, 하나의 forward에 같은 모델을 두 번 통과시키는 구조.

```python
z1 = self.projector(self.backbone(y1))
z2 = self.projector(self.backbone(y2))
```

### 2) All Gather

SimCLR은 **배치를 크게 가져갈수록 성능이 좋아진다**. 멀티 GPU 환경에서는 각 GPU가 자기 배치만큼의 샘플밖에 보지 못하므로, `all_gather` 를 통해 **모든 GPU의 임베딩을 한곳에 모은다**.

- 예: GPU 3개, per-GPU 배치 4 → 총 12개의 임베딩을 모든 GPU에서 공유.
- [역전파](/notes/machine-learning/core-concepts/backpropagation/) 시에도 gradient가 올바르게 전파되도록 `torch.autograd.Function` 을 상속한 `AllGather` 를 구현.

### 3) Normalize & Concat

- 두 임베딩을 L2 정규화한다. 정규화 후의 내적은 **코사인 유사도(cosine similarity)** 가 된다.
- 이후 `z1`, `z2` 를 concat 하여 크기 `2N × d` 짜리 행렬 `y` 를 만든다.

### 4) Calculate logit

- `y @ y.T` 로 모든 임베딩 쌍의 유사도 행렬을 한번에 계산한다. (크기: `2N × 2N`)
- 자기 자신과의 유사도(대각선)는 `fill_diagonal_(0)` 으로 제거한다.

### 5) Make label

> **왜 batch_size × 2 인가?**
> 전체 행(`2N`) 이 두 번 loop를 돈 것과 같은 인덱스 구조이기 때문이다.

- `y` 의 앞쪽 `N` 개는 `z1`, 뒤쪽 `N` 개는 `z2` 에 해당한다.
- 따라서 `z1[i]` 의 positive는 `y[N + i]` (즉 `z2[i]`), `z2[i]` 의 positive는 `y[i]` 이다.
- 이를 그대로 길이 `2N` 의 라벨 텐서로 만들어 `CrossEntropyLoss` 에 넘긴다.

### 6) Calculate loss

- `logits / tau` 에 대해 `F.cross_entropy` 를 적용 → **InfoNCE Loss** 와 동일한 형태가 된다.
- `tau` 가 작을수록 분포가 sharp 해져서 hard negative에 더 큰 gradient가 걸린다.

```python
loss = F.cross_entropy(logits / self.tau, labels, reduction='mean')
```

---

## 실제 코드
```python
import argparse
import builtins
import math
import os
import random
import shutil
import time
import warnings

import torch
import torch.nn as nn
import torch.nn.parallel
import torch.backends.cudnn as cudnn
import torch.distributed as dist
import torch.optim
import torch.multiprocessing as mp
import torch.utils.data
import torch.utils.data.distributed
import torchvision.transforms as transforms
import torchvision.datasets as datasets
import torchvision.models as models
import torchvision
import torch.nn.functional as F

from PIL import ImageFilter
from pathlib import Path
from tqdm import tqdm
from PIL import Image, ImageOps, ImageFilter

# torchvision에서 사용 가능한 모델 이름 목록 추출
model_names = sorted(name for name in models.__dict__
                     if name.islower() and not name.startswith("__")
                     and callable(models.__dict__[name]))

# ========================
# 학습 하이퍼파라미터 설정
# ========================
parser = argparse.ArgumentParser(description='PyTorch ImageNet Training')
parser.add_argument('--data', metavar='DIR', default='/mnt/MONG/benchmark/ImageNet/ILSVRC/Data/ImageNet',
                    help='path to dataset')
parser.add_argument('-a', '--arch', metavar='ARCH', default='resnet50', choices=model_names,
                    help='model architecture: ' + ' | '.join(model_names) + ' (default: resnet50)')
parser.add_argument('-j', '--workers', default=64, type=int, metavar='N',
                    help='number of data loading workers (default: 32)')
parser.add_argument('--epochs', default=100, type=int, metavar='N', help='number of total epochs to run')
parser.add_argument('--start-epoch', default=0, type=int, metavar='N', help='manual epoch number (useful on restarts)')
parser.add_argument('-b', '--batch-size', default=256, type=int, metavar='N',
                    help='mini-batch size (default: 512), this is the total '
                         'batch size of all GPUs on the current node when '
                         'using Data Parallel or Distributed Data Parallel')
parser.add_argument('--lr', '--learning-rate', default=0.2, type=float, metavar='LR',
                    help='initial (base) learning rate', dest='lr')
parser.add_argument('--momentum', default=0.9, type=float, metavar='M', help='momentum of SGD solver')
parser.add_argument('--wd', '--weight-decay', default=1e-4, type=float, metavar='W',
                    help='weight decay (default: 1e-4)', dest='weight_decay')
parser.add_argument('-p', '--print-freq', default=500, type=int, metavar='N', help='print frequency (default: 10)')
parser.add_argument('--resume', default=True, type=bool)
parser.add_argument('--world-size', default=-1, type=int, help='number of nodes for distributed training')
parser.add_argument('--rank', default=-1, type=int, help='node rank for distributed training')
parser.add_argument('--dist-url', default='tcp://224.66.41.62:23456', type=str,
                    help='url used to set up distributed training')
parser.add_argument('--gpu', default='0,1,2,3', type=str, help='GPU id to use.')

# SimCLR 관련 하이퍼파라미터
parser.add_argument('--projector', default='8192-8192-8192', type=str, metavar='MLP', help='projector MLP')
parser.add_argument('--tau', default=0.1, type=float, help='temperature (default: 0.1)')  # InfoNCE 온도 파라미터
parser.add_argument('--dim', default=2048, type=int, help='feature dimension (default: 2048)')
parser.add_argument('--pred-dim', default=512, type=int, help='hidden dimension of the predictor (default: 512)')
parser.add_argument('--fix-pred-lr', action='store_true', help='Fix learning rate for the predictor')
parser.add_argument('--checkpoint', default='./checkpoint', type=Path, metavar='DIR',
                    help='path to checkpoint directory')


def main():
    args = parser.parse_args()
    os.environ["CUDA_VISIBLE_DEVICES"] = args.gpu
    args.ngpus_per_node = len(args.gpu.split(','))
    args.rank = 0
    # 분산 학습을 위한 랜덤 포트 할당
    args.dist_url = f'tcp://localhost:{random.randrange(49152, 65535)}'
    args.world_size = args.ngpus_per_node
    args.distributed = True

    if args.rank == 0:
        args.checkpoint.mkdir(parents=True, exist_ok=True)
    print('start')
    # GPU 개수만큼 프로세스를 생성하여 분산 학습 시작
    torch.multiprocessing.spawn(main_worker, (args,), args.ngpus_per_node)


def main_worker(gpu, args):
    """각 GPU에서 실행되는 워커 함수"""
    args.gpu = gpu
    args.rank = gpu

    # NCCL 백엔드로 분산 프로세스 그룹 초기화
    torch.distributed.init_process_group(
        backend='nccl', init_method=args.dist_url,
        world_size=args.world_size, rank=args.rank)

    # 모델 생성
    print("=> creating model '{}'".format(args.arch))
    model = simclr(args)

    # 배치 사이즈에 비례하여 학습률 스케일링 (linear scaling rule)
    init_lr = args.lr * args.batch_size / 256

    torch.cuda.set_device(args.gpu)
    torch.backends.cudnn.benchmark = True
    model.cuda(args.gpu)

    # 분산 학습을 위한 SyncBatchNorm 변환 및 DDP 래핑
    model = torch.nn.SyncBatchNorm.convert_sync_batchnorm(model)
    per_batch_size = int(args.batch_size / args.ngpus_per_node)  # GPU당 배치 사이즈
    args.workers = args.ngpus_per_node
    model = torch.nn.parallel.DistributedDataParallel(model, device_ids=[args.gpu])
    optim_params = model.parameters()
    optimizer = torch.optim.SGD(optim_params, init_lr, momentum=args.momentum, weight_decay=args.weight_decay)

    # 체크포인트에서 학습 재개 (선택사항)
    if args.resume:
        if (args.checkpoint / 'checkpoint.pth').is_file():
            print("=> loading checkpoint '{}'".format(args.checkpoint))
            checkpoint = torch.load(args.checkpoint / 'checkpoint.pth', map_location='cpu')
            args.start_epoch = checkpoint['epoch']
            model.load_state_dict(checkpoint['model'])
            print("=> loaded checkpoint '{}' (epoch {})"
                  .format(args.checkpoint, '{}/checkpoint.pth'.format(checkpoint['epoch'])))
        else:
            print("=> no checkpoint found at '{}'".format(args.checkpoint))

    cudnn.benchmark = True

    # ========================
    # 데이터 로딩 및 증강 설정
    # ========================
    traindir = args.data

    # SimCLR의 핵심: 다양한 augmentation 조합 (Crop + Color가 가장 효과적)
    augmentation = [
        transforms.RandomResizedCrop(224, scale=(0.2, 1.)),
        transforms.RandomApply([
            transforms.ColorJitter(0.4, 0.4, 0.4, 0.1)  # 색상 왜곡 (brightness, contrast, saturation, hue)
        ], p=0.8),
        transforms.RandomGrayscale(p=0.2),              # 랜덤 그레이스케일 변환
        transforms.RandomApply([GaussianBlur([.1, 2.])], p=0.5),  # 가우시안 블러
        transforms.RandomHorizontalFlip(),               # 랜덤 좌우 반전
        Solarization(p=0.2),                             # 솔라리제이션
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])  # ImageNet 정규화
    ]

    # TwoCropsTransform: 하나의 이미지에서 2개의 augmented view 생성 (positive pair)
    train_dataset = datasets.ImageFolder(traindir, TwoCropsTransform(transforms.Compose(augmentation)))
    train_sampler = torch.utils.data.distributed.DistributedSampler(train_dataset)
    train_loader = torch.utils.data.DataLoader(
        train_dataset, batch_size=per_batch_size, num_workers=args.workers,
        drop_last=True, pin_memory=True, sampler=train_sampler)

    # ========================
    # 학습 루프
    # ========================
    for epoch in range(args.start_epoch, args.epochs):
        train_sampler.set_epoch(epoch)  # 분산 학습 시 epoch마다 셔플링을 위해 필요
        adjust_learning_rate(optimizer, init_lr, epoch, args)

        train(train_loader, model, optimizer, epoch, args)
        if args.rank == 0:
            save_model(args, args.checkpoint, epoch, model.module)

    if args.rank == 0:
        # 최종 백본 가중치만 저장 (downstream task에 사용)
        torch.save(model.module.backbone.state_dict(), args.checkpoint / 'resnet50.pth')


def train(train_loader, model, optimizer, epoch, args):
    """한 epoch 학습 수행"""
    batch_time = AverageMeter('Time', ':6.3f')
    data_time = AverageMeter('Data', ':6.3f')
    losses = AverageMeter('Loss', ':.4f')
    progress = ProgressMeter(
        len(train_loader),
        [batch_time, data_time, losses],
        prefix="Epoch: [{}]".format(epoch))

    print('=>  train start')
    model.train()

    end = time.time()
    for i, (images, _) in enumerate(tqdm(train_loader)):
        data_time.update(time.time() - end)

        # 두 augmented view를 GPU로 전송
        images[0] = images[0].cuda(args.gpu, non_blocking=True)
        images[1] = images[1].cuda(args.gpu, non_blocking=True)

        # forward: 두 view를 모델에 통과시켜 contrastive loss 계산
        loss = model(images[0], images[1])
        losses.update(loss.item(), images[0].size(0))

        # backward: 그래디언트 계산 및 SGD 업데이트
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

        if i % args.print_freq == 0 and args.gpu == 0:
            progress.display(i)


def adjust_learning_rate(optimizer, init_lr, epoch, args):
    """코사인 스케줄로 학습률 감소"""
    cur_lr = init_lr * 0.5 * (1. + math.cos(math.pi * epoch / args.epochs))
    for param_group in optimizer.param_groups:
        param_group['lr'] = cur_lr


class simclr(nn.Module):
    """SimCLR 모델: 백본(ResNet50) + Projection Head(MLP)"""
    def __init__(self, args):
        super().__init__()
        self.args = args
        self.tau = 0.1  # InfoNCE loss의 온도 파라미터 (낮을수록 분포가 sharp)
        self.backbone = torchvision.models.resnet50(zero_init_residual=True)
        self.backbone.fc = nn.Identity()  # FC 레이어 제거 (2048차원 feature 추출)

        # Projection Head: 2048 -> 128 -> 128 -> 128 (3-layer MLP)
        sizes = [2048] + list(map(int, '128-128-128'.split('-')))
        layers = []
        for i in range(len(sizes) - 2):
            layers.append(nn.Linear(sizes[i], sizes[i + 1], bias=False))
            layers.append(nn.BatchNorm1d(sizes[i + 1]))
            layers.append(nn.ReLU(inplace=True))
        layers.append(nn.Linear(sizes[-2], sizes[-1], bias=False))
        self.projector = nn.Sequential(*layers)

    def forward(self, y1, y2):
        # 1. 두 augmented view에서 임베딩 추출
        z1 = self.projector(self.backbone(y1))
        z2 = self.projector(self.backbone(y2))

        # 2. All Gather: 모든 GPU의 임베딩을 모음 (배치 크기 확대 효과)
        z1_list = [torch.zeros_like(z1, dtype=torch.float, device=z1.device) for _ in range(self.args.ngpus_per_node)]
        z2_list = [torch.zeros_like(z2, dtype=torch.float, device=z2.device) for _ in range(self.args.ngpus_per_node)]
        z1_list = AllGather.apply(z1_list, z1)
        z2_list = AllGather.apply(z2_list, z2)
        z1 = torch.cat(z1_list, 0)
        z2 = torch.cat(z2_list, 0)

        # 3. L2 정규화 후 두 view를 concat
        z1 = F.normalize(z1, dim=1)
        z2 = F.normalize(z2, dim=1)
        y = torch.cat([z1, z2], dim=0)

        # 4. 코사인 유사도 행렬 계산 (자기 자신과의 유사도는 0으로 설정)
        logits = y @ y.T
        logits.fill_diagonal_(0)

        # 5. 라벨 생성: z1[i]의 positive는 z2[i] (인덱스 batch_size+i)
        #    z2[i]의 positive는 z1[i] (인덱스 i)
        label1 = torch.arange(self.args.batch_size, self.args.batch_size * 2, dtype=torch.long, device=y1.device)
        label2 = torch.arange(0, self.args.batch_size, dtype=torch.long, device=y1.device)
        labels = torch.cat([label1, label2], dim=0)

        # 6. InfoNCE Loss 계산: cross_entropy(logits/tau, labels)
        loss = F.cross_entropy(logits / self.tau, labels, reduction='mean')
        return loss


class GaussianBlur(object):
    """랜덤 가우시안 블러 augmentation"""
    def __init__(self, p):
        self.p = p

    def __call__(self, img):
        if random.random() < self.p:
            sigma = random.random() * 1.9 + 0.1
            return img.filter(ImageFilter.GaussianBlur(sigma))
        else:
            return img


class Solarization(object):
    """랜덤 솔라리제이션 augmentation (픽셀값 반전 효과)"""
    def __init__(self, p):
        self.p = p

    def __call__(self, img):
        if random.random() < self.p:
            return ImageOps.solarize(img)
        else:
            return img


class TwoCropsTransform:
    """하나의 이미지에서 두 개의 augmented crop을 생성 (positive pair)"""
    def __init__(self, base_transform):
        self.base_transform = base_transform

    def __call__(self, x):
        q = self.base_transform(x)
        k = self.base_transform(x)
        return q, k


def save_model(args, checkpoint, epoch, model):
    """모델 체크포인트 저장"""
    torch.save(
        {
            'epoch': epoch,
            'args': args,
            'model': model.state_dict()
        },
        f=checkpoint+'/checkpoint.pth'
    )


class AverageMeter(object):
    """학습 중 메트릭(loss, time 등)의 평균값을 추적하는 유틸리티"""
    def __init__(self, name, fmt=':f'):
        self.name = name
        self.fmt = fmt
        self.reset()

    def reset(self):
        self.val = 0
        self.avg = 0
        self.sum = 0
        self.count = 0

    def update(self, val, n=1):
        self.val = val
        self.sum += val * n
        self.count += n
        self.avg = self.sum / self.count

    def __str__(self):
        fmtstr = '{name} {val' + self.fmt + '} ({avg' + self.fmt + '})'
        return fmtstr.format(**self.__dict__)


class ProgressMeter(object):
    """학습 진행 상황 출력 유틸리티"""
    def __init__(self, num_batches, meters, prefix=""):
        self.batch_fmtstr = self._get_batch_fmtstr(num_batches)
        self.meters = meters
        self.prefix = prefix

    def display(self, batch):
        entries = [self.prefix + self.batch_fmtstr.format(batch)]
        entries += [str(meter) for meter in self.meters]
        print('\t'.join(entries))

    def _get_batch_fmtstr(self, num_batches):
        num_digits = len(str(num_batches // 1))
        fmt = '{:' + str(num_digits) + 'd}'
        return '[' + fmt + '/' + fmt.format(num_batches) + ']'


def accuracy(output, target, topk=(1,)):
    """top-k 정확도 계산"""
    with torch.no_grad():
        maxk = max(topk)
        batch_size = target.size(0)

        _, pred = output.topk(maxk, 1, True, True)
        pred = pred.t()
        correct = pred.eq(target.view(1, -1).expand_as(pred))

        res = []
        for k in topk:
            correct_k = correct[:k].reshape(-1).float().sum(0, keepdim=True)
            res.append(correct_k.mul_(100.0 / batch_size))
        return res


class AllGather(torch.autograd.Function):
    """분산 학습에서 all_gather 수행 (역전파 그래디언트 전달 지원)"""
    @staticmethod
    def forward(ctx, tensor_list, tensor):
        dist.all_gather(tensor_list, tensor)
        return tuple(tensor_list)

    @staticmethod
    def backward(ctx, *grad_list):
        grad_list = list(grad_list)
        rank = dist.get_rank()
        # 각 GPU로 그래디언트를 reduce하여 전달
        dist_ops = [
            dist.reduce(grad_list[i], i, async_op=True) for i in range(dist.get_world_size())
        ]
        for op in dist_ops:
            op.wait()
        return None, grad_list[rank]


if __name__ == '__main__':
    main()
```

---

## 관련 개념
- [SSL Overview](/notes/machine-learning/ssl/ssl-overview/)
- [MoCo](/notes/machine-learning/ssl/moco/)
- [BYOL](/notes/machine-learning/ssl/byol/)
