"""An original inspired-by blend from public notes only."""

# 30 g batch, weighed on a kitchen scale. Inspired by the public note
# pyramid (blackcurrant/pear; iris/jasmine/orange blossom; praline/
# vanilla/patchouli/tonka) — not the proprietary formula.
INGREDIENTS = [
    ("perfumer's alcohol", 24.0),
    ("vanilla extract (10% in alcohol)", 2.4),
    ("tonka bean absolute (10%)", 0.9),
    ("praline accord / ethyl maltol (10%)", 0.6),
    ("patchouli oil", 0.3),
    ("iris butter (10%)", 0.6),
    ("jasmine absolute (10%)", 0.45),
    ("orange blossom absolute (10%)", 0.3),
    ("blackcurrant bud absolute (10%)", 0.3),
    ("pear ester accord (10%)", 0.15),
]

STEPS = [
    "Weigh the alcohol into a clean glass bottle.",
    "Add base notes first (vanilla, tonka, praline, patchouli), swirl 30 seconds.",
    "Add heart notes (iris, jasmine, orange blossom), then top notes (blackcurrant, pear).",
    "Cap, shake gently, macerate in a dark cupboard 2-3 weeks, shaking every other day.",
    "Rest 48 hours, then decant into a spray bottle; wear within 6 months.",
]

SAFETY = "Patch-test on inner elbow and wait 24 hours before wearing; stop if irritation occurs."


def recipe() -> str:
    lines = ["Kitchen Perfumery — inspired-by sweet floral (30 g)"]
    lines += [f"- {name}: {grams:g} g" for name, grams in INGREDIENTS]
    lines += [f"{i}. {step}" for i, step in enumerate(STEPS, 1)]
    lines.append("Safety: " + SAFETY)
    return "\n".join(lines)


def emit() -> None:
    from pathlib import Path

    total = sum(g for _, g in INGREDIENTS)
    assert abs(total - 30.0) < 0.01, f"batch totals {total} g, not 30 g"
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(recipe() + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit()
