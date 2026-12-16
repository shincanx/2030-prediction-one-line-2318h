"""The Toothbrush Snitches — a one-line 2030 prediction for make.fun."""

import os

PREDICTION = (
    "In 2030, my toothbrush will text my dentist: "
    "'He's been lying about flossing since 2027.' "
    "I'll finally floss daily, motivated purely by shame."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PREDICTION)


if __name__ == "__main__":
    main()
