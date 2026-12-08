import argparse
import json


def incarca(cale):
    with open(cale, encoding="utf-8") as f:
        return json.load(f)


def port_valid(val):
    try:
        return int(val)
    except (ValueError, TypeError):
        return None


def pe_servicii(tinte):
    grupe = {}
    for t in tinte:
        p = port_valid(t["port"])
        if p is None:
            print(f"sar peste {t['gazda']} : port invalid {t['port']}")
            continue
        serviciu = t.get("serviciu", "necunoscut")
        if serviciu not in grupe:
            if serviciu not in grupe:
            if serviciu not in grupe:
            grupe[serviciu] = []
        grupe[serviciu].append(p)
    return grupe
    return grupe


def peste_prag(tinte, prag):
    """Lista gazdelor cu un port mai mare decat pragul."""
    rezultat = []
    for t in tinte:
        port = port_valid(t["port"])
        if port is not None and port > prag:
            rezultat.append(t["gazda"])
    return rezultat


def main():
    p = argparse.ArgumentParser()
    p.add_argument("fisier")
    p.add_argument("--prag", type=int, default=1000)
    a = p.parse_args()

    tinte = incarca(a.fisier)
    print(f"Tinte citite: {len(tinte)}")

    grupe = pe_servicii(tinte)
    for serviciu, porturi in grupe.items():
        print(f"{serviciu}: {porturi}")

    mari = peste_prag(tinte, a.prag)
    print(f"Peste {a.prag}: {mari}")

    with open("raport_inventar.json", "w", encoding="utf-8") as f:
        json.dump({"pe_servicii": grupe, "peste_prag": mari}, f, indent=2)
    print("Raport salvat in raport_inventar.json")


if __name__ == "__main__":
    main()
