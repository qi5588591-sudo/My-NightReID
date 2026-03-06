import os
import re

def rename_images(folder):
    pattern = re.compile(r'(\d+)[LR](\d+)C(\d+)\.jpg')

    for fname in os.listdir(folder):
        match = pattern.match(fname)
        if match is None:
            continue

        pid, camid, frame = match.groups()
        new_name = f"{pid}_c{camid}_{frame}.jpg"

        src = os.path.join(folder, fname)
        dst = os.path.join(folder, new_name)

        if not os.path.exists(dst):
            os.rename(src, dst)

for subdir in [
    'bounding_box_train',
    'bounding_box_test',
    'query',
    'bounding_box_test_withDistractors',
    'bounding_box_test-528-noDistractors',
    'bounding_box_test-1000-noDistractors',
    'distractor',
    'query-1000',
]:
    rename_images(subdir)

print("Renaming done.")
