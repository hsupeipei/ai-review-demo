def resting_energy(weight_kg: float) -> float:
    """回傳狗的靜止能量需求 RER (kcal/day)。"""
    return 60 * weight_kg ** 0.75
