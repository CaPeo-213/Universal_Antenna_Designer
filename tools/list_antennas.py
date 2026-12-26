"""Inspect installed providers offline with python -m tools.list_antennas."""

from antennas.catalog import REGISTRY


def main():
    for spec in REGISTRY.search():
        dimensions, code = REGISTRY.generate(spec.key)
        print(
            f"{spec.family} / {spec.key} | {spec.name} | {len(dimensions)} fields | {len(code)} VBA characters"
        )


if __name__ == "__main__":
    main()
