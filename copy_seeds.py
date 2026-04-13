import os
import shutil

source_dir = r"C:\Users\My Pc\.gemini\antigravity\brain\7566d5bf-2947-4946-9313-50af70e5ad93"
target_dir = r"c:\Users\My Pc\Desktop\ART-HIVE\app\static\img\seed"

# Corrected filenames based on previous generation output
files_to_copy = {
    "seed_new_1_1774939768923.png": "seed_new_1.png",
    "seed_new_2_1774939871700.png": "seed_new_2.png",
    "seed_new_3_1774939899883.png": "seed_new_3.png",
    "seed_new_4_1774939942021.png": "seed_new_4.png",
}

for src_name, target_name in files_to_copy.items():
    src_path = os.path.join(source_dir, src_name)
    target_path = os.path.join(target_dir, target_name)
    if os.path.exists(src_path):
        shutil.copy2(src_path, target_path)
        print(f"Copied {src_name} to {target_name}")
    else:
        print(f"Source file not found: {src_name}")
