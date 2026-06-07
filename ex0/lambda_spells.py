# def artifact_sorter(artifacts: list[dict]) -> list[dict]
# def power_filter(mages: list[dict], min_power: int) -> list[dict]
# def spell_transformer(spells: list[str]) -> list[str]
# def mage_stats(mages: list[dict]) -> dict

def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    return (sorted(artifacts, key = lambda x: x['power'], reverse = True))

def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    return list(filter(lambda m: m['power'] >= min_power, mages))

def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda s: f"* {s} *", spells))

def mage_stats(mages: list[dict]) -> dict:
    if not mages:
        return {'max_power': 0, 'min_power': 0, 'avg_power': 0.0}
    h_m: int = max(mages, key = lambda h_m: h_m['power'])
    l_m: int = min(mages, key = lambda l_m: l_m['power'])

    avg: float = round((sum(m['power'] for m in mages)) / len(mages), 2)

    return {
        'max_power': h_m['power'],
        'min_power': l_m['power'],
        'avg_power': avg
    }

if __name__ == "__main__":
    print("\nTesting artifact sorter...")
    a_s = [{'name': 'Fire Staff', 'power': 92, 'type': 'accessory'},
           {'name': 'Crystal Orb', 'power': 85, 'type': 'focus'},
           {'name': 'Lightning Rod', 'power': 100, 'type': 'accessory'},
           {'name': 'Shadow Blade', 'power': 109, 'type': 'relic'}]
    artifact_sorter(a_s)
    print(f"{a_s[0].get('name')} ({a_s[0].get('power')} power) comes before", end=" ")
    print(f"{a_s[1].get('name')} ({a_s[1].get('power')} power)")
    print("\nTesting spell transformer...")
    a = spell_transformer(["fireball", "heal", "shield"])
    for i in a:
        print(i, end = " ")