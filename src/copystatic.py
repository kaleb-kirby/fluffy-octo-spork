import os
import shutil


def copy_files_recursive(source_dir_path: str, dest_dir_path: str) -> None:
    if not os.path.exists(dest_dir_path):
        os.mkdir(dest_dir_path)

    for item in os.listdir(source_dir_path):
        from_path = os.path.join(source_dir_path, item)
        to_path = os.path.join(dest_dir_path, item)

        if os.path.isfile(from_path):
            print(f"Copying file: {from_path} -> {to_path}")
            shutil.copy(from_path, to_path)
        else:
            print(f"Copying directory: {from_path} -> {to_path}")
            copy_files_recursive(from_path, to_path)


def copy_static_to_public(source_dir: str = "static", dest_dir: str = "public") -> None:
    if os.path.exists(dest_dir):
        print(f"Cleaning target directory: {dest_dir}")
        shutil.rmtree(dest_dir)

    print(f"Copying static files from {source_dir} to {dest_dir}...")
    copy_files_recursive(source_dir, dest_dir)