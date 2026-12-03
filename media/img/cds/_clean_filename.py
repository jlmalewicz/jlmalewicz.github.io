from pathlib import Path

img_dir = Path("/home/jlm/jlmalewicz.github.io/media/img/cds/")


for file_path in img_dir.iterdir():
    if "’" in file_path.name:
        clean_name = file_path.name.replace("’","'")
        clean_path = file_path.with_name(clean_name)
        file_path.rename(clean_path)

        print(f"renamed: {file_path.name} -----> {clean_name}")