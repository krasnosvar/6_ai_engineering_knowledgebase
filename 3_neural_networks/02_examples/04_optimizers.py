"""CPU. Одни и те же мини-пакеты для четырёх оптимизаторов."""
import torch
from torch import optim

for name, method, options in [
    ("SGD", optim.SGD, {}),
    ("Momentum", optim.SGD, {"momentum": .9}),
    ("RMSprop", optim.RMSprop, {}),
    ("Adam", optim.Adam, {}),
]:
    w = torch.tensor(0., requires_grad=True)
    opt = method([w], lr=.05, **options)
    schedule = optim.lr_scheduler.StepLR(opt, step_size=40, gamma=.5)
    for epoch in range(80):
        for target in (1., 3.):
            opt.zero_grad()
            (w - target).square().backward()
            torch.nn.utils.clip_grad_norm_([w], 4.)
            opt.step()
        schedule.step()
        if epoch in (0, 39, 79):
            print(name, epoch + 1, w.item(), (w.item()-2)**2 + 1)
    assert abs(w.item() - 2) < .25
