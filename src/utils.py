import os
import shutil


def copy_contents(src: str, dst: str, delete_existing: bool = True):
    if delete_existing and os.path.exists(dst):
        shutil.rmtree(dst)
        os.mkdir(dst)

    dirs_and_files = [os.path.join(src, item) for item in os.listdir(src)]
    for item in dirs_and_files:
        if os.path.isfile(item):
            filename = os.path.basename(item)
            shutil.copy(item, os.path.join(dst, filename))
        elif os.path.isdir(item):
            new_dst = item.replace(src, dst)
            os.mkdir(new_dst)
            copy_contents(item, new_dst, delete_existing=False)
