import os
import re

# 旧格式：0099R1C001.jpg / 0099L2C033.jpg
old_pattern = re.compile(r'(\d+)[LR](\d)C(\d+)\.jpg')

# 新格式：0001_c1_001.jpg（已经 OK 的）
new_pattern = re.compile(r'\d+_c\d+_\d+\.jpg')

def process_dir(dir_path):
    print(f"\nProcessing {dir_path}")
    count = 0

    for fname in os.listdir(dir_path):
        # 已经是新格式，直接跳过
        if new_pattern.fullmatch(fname):
            continue

        m = old_pattern.fullmatch(fname)
        if m:
            pid, camid, frame = m.groups()
            new_name = f"{pid}_c{camid}_{frame}.jpg"

            src = os.path.join(dir_path, fname)
            dst = os.path.join(dir_path, new_name)

            if not os.path.exists(dst):
                os.rename(src, dst)
                count += 1
            else:
                # 极少数情况下防止重名
                os.remove(src)

    print(f"Renamed {count} files.")

base_dir = os.getcwd()
for sub in ['bounding_box_train',
    'bounding_box_test',
    'query',
    'bounding_box_test_withDistractors',
    'bounding_box_test-528-noDistractors',
    'bounding_box_test-1000-noDistractors',
    'distractor',
    'query-1000',]:
    process_dir(os.path.join(base_dir, sub))

print("\nAll done.")
