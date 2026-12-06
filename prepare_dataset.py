from pathlib import Path
from shutil import copy2

import yaml

project = Path(__file__).resolve().parent
source = project / "dataset_raw"
destination = project / "dataset_static"

original_config = yaml.safe_load((source / "data.yaml").read_text())
original_names = original_config["names"]

kept_ids = [
    class_id
    for class_id, letter in enumerate(original_names)
    if letter not in {"J", "Z"}
]
new_ids = {old_id: new_id for new_id, old_id in enumerate(kept_ids)}

for split in ("train", "valid", "test"):
    output_images = destination / split / "images"
    output_labels = destination / split / "labels"
    output_images.mkdir(parents=True, exist_ok=True)
    output_labels.mkdir(parents=True, exist_ok=True)

    copied = 0
    skipped = 0
    for image in sorted((source / split / "images").iterdir()):
        if image.suffix.lower() not in {".jpg", ".jpeg", ".png", ".webp"}:
            continue

        label = source / split / "labels" / f"{image.stem}.txt"
        rows = [line.split() for line in label.read_text().splitlines() if line.strip()]

        if any(int(row[0]) not in new_ids for row in rows):
            skipped += 1
            continue

        updated_rows = [
            " ".join([str(new_ids[int(row[0])]), *row[1:]])
            for row in rows
        ]
        copy2(image, output_images / image.name)
        (output_labels / label.name).write_text(
            "".join(f"{row}\n" for row in updated_rows), encoding="utf-8"
        )
        copied += 1

    print(f"{split}: {copied} images copied, {skipped} excluded")

config = {
    "path": destination.as_posix(),
    "train": "train/images",
    "val": "valid/images",
    "test": "test/images",
    "names": [original_names[class_id] for class_id in kept_ids],
}
(destination / "data.yaml").write_text(
    yaml.safe_dump(config, sort_keys=False), encoding="utf-8"
)
print(f"Ready: {len(kept_ids)} letters in {destination.name}")