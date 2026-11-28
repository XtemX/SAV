import math

strategies = [
    "s1 (Жито)",
    "s2 (Овес)",
    "s3 (Пшениця)",
    "s4 (Гречка)"
]

F = [
    [15, 10, 9, 7],
    [19, 13, 8, 6],
    [20, 12, 12, 4],
    [21, 15, 10, 4]
]

priority_order = [1, 2, 0, 3]
n = len(priority_order)

P = [0.0] * n
denominator = 2**n - 1

for rank, state_idx in enumerate(priority_order, start=1):
    P[state_idx] = (2**(n - rank)) / denominator

print("Оцінки ймовірностей станів середовища P:")
for i, p in enumerate(P, start=1):
    print(f"  p_{i} = {p:.4f} ({int(round(p * denominator))}/{denominator})")
print("-" * 75)

results = []

for idx, name in enumerate(strategies):
    row = F[idx]
    bayes = sum(p * f for p, f in zip(P, row))
    variance = sum(p * ((f - bayes) ** 2) for p, f in zip(P, row))
    std_dev = math.sqrt(variance)
    cv = std_dev / bayes
    
    results.append({
        "name": name,
        "bayes": bayes,
        "variance": variance,
        "std_dev": std_dev,
        "cv": cv
    })

print(f"{'Стратегія':<15} | {'Байєс (B+)':<12} | {'Дисперсія (D-)':<15} | {'СКВ (sigma)':<12} | {'Коеф. вар. (CV-)':<16}")
print("-" * 75)
for r in results:
    print(f"{r['name']:<15} | {r['bayes']:<12.2f} | {r['variance']:<15.2f} | {r['std_dev']:<12.4f} | {r['cv']:<7.4f} ({r['cv']*100:.2f}%)")
print("-" * 75)

opt_var = min(results, key=lambda x: x["variance"])
opt_cv = min(results, key=lambda x: x["cv"])

print(f"Оптимальне рішення за критерієм мінімальної дисперсії: {opt_var['name']} (D = {opt_var['variance']:.2f})")
print(f"Оптимальне рішення за критерієм мінімального коефіцієнта варіації: {opt_cv['name']} (CV = {opt_cv['cv']*100:.2f}%)")