"""python run.py : was it skill? The rule from the first project, explained three times, then five industries."""
from factors import explain, load_factors, load_industries, momentum_rule

factors, safe = load_factors()
industries = load_industries()["1989":]
extra = (momentum_rule(industries)["1990":] - safe).dropna()          # what we earned above the safe rate


def line(name, e):
    print(f"{name:22} earned {e['profit']:6.1%}  alpha {e['alpha']:6.1%}  t {e['t']:5.2f}  R2 {e['r2']:.2f}")


for years, (first, last) in {"old years": ("1990", "2009"), "new years": ("2010", "2026")}.items():
    print(f"\n{years}, {first} to {last}")
    part = extra[first:last]
    line("market only", explain(part, factors[["market"]]))
    line("market, small, cheap", explain(part, factors[["market", "small", "cheap"]]))
    all_six = explain(part, factors)
    line("all six", all_six)
    print("   betas ", {name: round(float(b), 2) for name, b in all_six["betas"].items()})
    print("   gave  ", {name: f"{g:.1%}" for name, g in all_six["given"].items()})

print("\nfive industries, 2010 to 2026")
for code, name in {"Softw": "software", "Banks": "banks", "Util": "electricity and water", "Oil": "oil", "Gold": "gold"}.items():
    e = explain((industries[code] - safe)["2010":], factors)
    line(name, e)
    print("   betas ", {n: round(float(b), 2) for n, b in e["betas"].items()})
