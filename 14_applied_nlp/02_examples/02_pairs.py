"""CPU. Обучение двух башен и маленького совместного классификатора."""
import torch
from torch import nn

torch.manual_seed(11)
torch.set_num_threads(2)
# Каждая строка кодирует присутствие слов из общего словаря.
requests = ["пароль vpn", "ремонт сети", "ошибка базы", "доступ почта"]
docs = ["vpn сменить пароль", "сети ремонт", "базы ошибка", "почта доступ"]
words = sorted(set(" ".join(requests + docs).split()))


def encode(rows):
    return torch.tensor([[float(w in s.split()) for w in words] for s in rows])


x, y = encode(requests), encode(docs)
q, d = [nn.Linear(len(words), 6) for _ in range(2)]
# Строка 0 должна найти документ 0, строка 1 - документ 1 и так далее.
target = torch.arange(len(x))
opt = torch.optim.Adam([*q.parameters(), *d.parameters()], lr=.05)
for _ in range(60):
    opt.zero_grad()
    # Из двух таблиц 4 × 6 получаем 4 × 4 оценки всех пар запрос-документ.
    # Для каждого запроса повышаем вероятность документа на диагонали.
    loss = nn.functional.cross_entropy(q(x) @ d(y).T, target)
    loss.backward()
    opt.step()

# Второй этап видит пару и совпадения слов. Это упрощение cross-encoder.
joint = nn.Sequential(nn.Linear(3 * len(words), 12), nn.ReLU(),
                      nn.Linear(12, 1))
opt = torch.optim.Adam(joint.parameters(), lr=.04)
a, b = torch.broadcast_tensors(x[:, None, :], y[None, :, :])
# В третьей части каждой строки единицы стоят у слов, общих для пары.
features = torch.cat([a, b, a*b], dim=-1)
for _ in range(80):
    opt.zero_grad()
    scores = joint(features).squeeze(-1)
    loss = nn.functional.binary_cross_entropy_with_logits(scores, torch.eye(4))
    loss.backward()
    opt.step()

with torch.no_grad():
    candidates = (q(x) @ d(y).T).topk(2).indices
    reranked = joint(features).squeeze(-1).gather(1, candidates)
    # argmax выбирает позицию 0 или 1 внутри пары кандидатов.
    # gather возвращает исходный номер документа на этой позиции.
    answer = candidates.gather(1, reranked.argmax(1, keepdim=True)).flatten()
    print("Индексы на обучающих данных", answer.tolist())
    assert torch.equal(answer, target)
    print("Новый запрос", (q(encode(["пароль"])) @ d(y).T).argsort(1, descending=True))
