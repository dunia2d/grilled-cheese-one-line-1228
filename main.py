"""Entry for make.fun bounty: One-Line Recipe for the Perfect Grilled Cheese Sandwich"""
import os

ENTRY = 'Mayo outsides of sourdough edge to edge, fill with grated sharp cheddar and mozzarella, cook low in a dry pan 4 min a side till gold, sprinkling parmesan under the final flip for a lacy cheese crust.'


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("./output", exist_ok=True)
        with open("./output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
