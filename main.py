"""Emit a thumbnail-first studio product-photo prompt formula."""

import os

ENTRY = (
    "Swap [PRODUCT] only: square e-commerce hero photo, "
    "[PRODUCT: material + colour + name] at 80% of frame, centred on "
    "[BACKGROUND: seamless matte ivory sweep]; [ANGLE: 30-degree high "
    "three-quarter]; [LENS: 85mm, f/8, tack-sharp]; [LIGHTING: softbox "
    "upper-left, bounce fill right, soft shadow below]; "
    "[STYLE: premium catalogue, true colour, thumbnail-legible, no hands, "
    "props, text or watermark].\n"
    "Example: square e-commerce hero photo, matte sage ceramic conical "
    "pour-over dripper with side handle at 80% of frame, centred on seamless "
    "matte ivory sweep; 30-degree high three-quarter; 85mm, f/8, tack-sharp; "
    "softbox upper-left, bounce fill right, soft shadow below; premium "
    "catalogue, true colour, thumbnail-legible, no hands, props, text or "
    "watermark."
)


def main():
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
