import os
import shutil

from markdown_parser import extract_title
from markdown_to_html import markdown_to_html_node


def generate_page(
    from_path: str,
    template_path: str,
    dest_path: str,
    basepath: str,
):
    print(f"Generating page from `{from_path}` to `{dest_path}` using `{template_path}`")

    with open(from_path, "r") as f:
        md = f.read()

    with open(template_path, "r") as f:
        template = f.read()

    html_node = markdown_to_html_node(md)
    content = html_node.to_html()

    title = extract_title(md)

    html = template.replace("{{ Title }}", title)
    html = html.replace("{{ Content }}", content)

    # replace the link paths
    html = html.replace('href="/', f'href="{basepath}')
    html = html.replace('src="/', f'src="{basepath}')

    with open(dest_path, "w") as f:
        f.write(html)


def generate_pages_recursive(
    content_dir_path: str,
    template_path: str,
    dest_dir_path: str,
    basepath: str,
):
    dirs_and_files = [os.path.join(content_dir_path, item) for item in os.listdir(content_dir_path)]
    for item in dirs_and_files:
        if os.path.isfile(item):
            if item.endswith(".md"):
                filename = item.replace(content_dir_path, dest_dir_path).replace(".md", ".html")
                # os.mkdir(os.path.dirname(filename))
                generate_page(item, "template.html", filename, basepath)
        elif os.path.isdir(item):
            new_dest = item.replace(content_dir_path, dest_dir_path)
            os.mkdir(new_dest)
            generate_pages_recursive(item, template_path, new_dest, basepath)
