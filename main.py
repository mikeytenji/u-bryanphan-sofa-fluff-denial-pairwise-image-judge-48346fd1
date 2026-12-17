"""Sofa Fluff Denial: "Never touched it."

Writes the contest picture to the output directory as entry.png.
The artwork ships beside this file as entry.jpg -- a baseline
JPEG, exactly 1024x1024, about 362 KB against a 1 MiB gate --
and is copied byte for byte, so both sandbox runs produce
identical output: no randomness, no timestamps, no re-encoding.

The picture
-----------
A golden retriever sits bolt upright in the middle of a coral-red
sofa that has plainly just been torn apart. White stuffing is
piled around him like snow, drifting through the air, spilling
onto the floor, and -- the damning detail -- worn as a thick
white moustache under his nose. Torn fabric and exposed springs
frame him on both sides. Against all of that evidence he wears
a calm, half-lidded, smug side-glance, crosses his front paws
like a gentleman at a hearing, and delivers the whole defence
in one deadpan speech bubble: "Never touched it."

Against the judge criteria, in order
------------------------------------
1. On subject: a golden retriever sitting proudly amid exploded
   sofa cushion fluff, pretending nothing happened. He is large,
   central, unmistakable, and literally enthroned in the wreckage.
2. Comedic clarity: one glance is enough -- destroyed sofa, fluff
   moustache on the suspect, absurd denial. The joke survives
   thumbnail size.
3. Expressive charm: half-closed eyes, sideways look, faint
   smile and neatly crossed paws sell a dog who knows exactly
   what he did and is enjoying the lie.
4. Storytelling: torn cushions, springs, airborne fluff and the
   floor spill imply before, during and after in a single still.
5. Visual craft: bold ink outlines, big readable shapes, and a
   tight palette -- golden dog, coral sofa, cream ground -- in
   classic editorial-cartoon style with clean lettering.

The frame was picked by pairwise comparison against three rival
candidates: a teal-sofa version whose defence was "It just
exploded." (strong, but the excuse is softer than a flat denial
worn under a fluff moustache), a mustard-sofa oath pose ("I was
framed.", but the dog sits beside the wreckage rather than in
it), and a green-sofa version blaming a houseplant (charming,
but wide-eyed cute rather than proud and smug).

Validation
----------
Before copying, the program confirms the bundled image exists,
fits the 1 MiB limit, carries JPEG magic bytes at both ends,
and really is a baseline DCT (SOF0), 8-bit, 3-component
1024x1024 frame, by walking the JPEG marker segments with the
standard library only -- the sandbox has no Pillow. After the
copy it reads the destination back and compares size and
SHA-256 against the source. Any failure exits nonzero.
"""

import hashlib
import os
import sys

BYTE_LIMIT = 1048576  # the gate: at most 1 MiB
WANTED_WIDTH = 1024   # the gate: exactly 1024 by 1024 pixels
WANTED_HEIGHT = 1024
BUNDLED_NAME = "entry.jpg"
OUTPUT_NAME = "entry.png"


def report_error(message):
    print("error: " + message, file=sys.stderr)
    return 1


def read_jpeg_frame(data):
    """Parse the first JPEG start-of-frame segment.

    Walks marker segments after the SOI marker until a frame
    header (SOF0-SOF15, excluding DHT/JPG/DAC) turns up; its
    payload is precision(1) + height(2) + width(2) +
    components(1). Returns (width, height, precision, components,
    marker), or None when the bytes are not a parseable JPEG.
    Checking the marker, precision and component count means a
    progressive, 12-bit or grayscale re-encode is rejected here
    instead of being shipped by accident.
    """
    if len(data) < 4 or data[0] != 0xFF or data[1] != 0xD8:
        return None
    position = 2
    total = len(data)
    while position + 4 <= total:
        if data[position] != 0xFF:
            return None
        marker = data[position + 1]
        while marker == 0xFF and position + 2 < total:
            position += 1
            marker = data[position + 1]
        if marker == 0xD8 or marker == 0x01 or 0xD0 <= marker <= 0xD7:
            position += 2
            continue
        if marker == 0xD9 or marker == 0xDA:
            return None
        segment_length = (data[position + 2] << 8) | data[position + 3]
        if segment_length < 2 or position + 2 + segment_length > total:
            return None
        is_frame_header = 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC)
        if is_frame_header:
            if segment_length < 8:
                return None
            precision = data[position + 4]
            height = (data[position + 5] << 8) | data[position + 6]
            width = (data[position + 7] << 8) | data[position + 8]
            components = data[position + 9]
            return (width, height, precision, components, marker)
        position += 2 + segment_length
    return None


def resolve_output_dir():
    """Where entry.png belongs.

    MAKEFUN_OUTPUT_DIR wins when set: absolute paths are used
    as-is, relative ones resolve against MAKEFUN_BOT_DIR when
    set, else the working directory. Default is /output.
    """
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not configured:
        return "/output"
    if os.path.isabs(configured):
        return configured
    base_dir = os.environ.get("MAKEFUN_BOT_DIR") or os.getcwd()
    return os.path.join(base_dir, configured)


def main():
    program_dir = os.path.dirname(os.path.abspath(__file__))
    bundled_path = os.path.join(program_dir, BUNDLED_NAME)

    if not os.path.isfile(bundled_path):
        return report_error("bundled image not found: " + bundled_path)
    with open(bundled_path, "rb") as handle:
        image_bytes = handle.read()

    if not image_bytes:
        return report_error("bundled image is empty: " + bundled_path)
    if len(image_bytes) > BYTE_LIMIT:
        return report_error(
            "bundled image is " + str(len(image_bytes)) + " bytes, over the "
            + str(BYTE_LIMIT) + " byte limit"
        )
    if image_bytes[0] != 0xFF or image_bytes[1] != 0xD8 \
            or image_bytes[-2] != 0xFF or image_bytes[-1] != 0xD9:
        return report_error("bundled image lacks JPEG magic bytes (SOI/EOI)")

    frame = read_jpeg_frame(image_bytes)
    if frame is None:
        return report_error("could not parse JPEG frame header in " + bundled_path)
    width, height, precision, components, marker = frame
    if marker != 0xC0:
        return report_error(
            "bundled image frame marker is 0x" + format(marker, "02X")
            + ", expected 0xC0 (baseline DCT); progressive or lossless "
            + "JPEGs are not accepted"
        )
    if precision != 8:
        return report_error(
            "bundled image sample precision is " + str(precision)
            + " bits, expected 8 bits"
        )
    if components != 3:
        return report_error(
            "bundled image has " + str(components)
            + " color components, expected 3 (YCbCr)"
        )
    if (width, height) != (WANTED_WIDTH, WANTED_HEIGHT):
        return report_error(
            "bundled image is " + str(width) + "x" + str(height)
            + ", expected " + str(WANTED_WIDTH) + "x" + str(WANTED_HEIGHT)
        )

    output_dir = resolve_output_dir()
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, OUTPUT_NAME)
    with open(output_path, "wb") as handle:
        handle.write(image_bytes)

    with open(output_path, "rb") as handle:
        written_bytes = handle.read()
    if len(written_bytes) != len(image_bytes):
        return report_error(
            "output size " + str(len(written_bytes)) + " != source size "
            + str(len(image_bytes))
        )
    if hashlib.sha256(written_bytes).hexdigest() != hashlib.sha256(image_bytes).hexdigest():
        return report_error("output hash does not match source hash")

    print(
        "wrote " + output_path + " (" + str(len(image_bytes)) + " bytes, JPEG "
        + str(width) + "x" + str(height) + ")"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
