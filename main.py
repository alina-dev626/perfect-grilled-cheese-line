import os

RECIPE = (
    "Mayo two sourdough slices outside edge-to-edge, add 2oz each sharp "
    "cheddar/mozzarella spilling over edges, cold pan on low 4 min/side, "
    "lid first 3 min, till spill crisps to frico skirt, rest 1 min."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
