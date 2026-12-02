from markdown_parser import extract_title
from markdown_to_html import markdown_to_html_node


def generate_page(from_path: str, template_path: str, dest_path: str):
    print(f"Generating page from `{from_path}` to `{dest_path}` using `{template_path}`")

    with open(from_path, "r") as f:
        md = f.read()

    with open(template_path, "r") as f:
        template = f.read()

    html_node = markdown_to_html_node(md)
    content = html_node.to_html()

    title = extract_title(md)
    print(title)

    html = template.replace("{{ Title }}", title)
    html = html.replace("{{ Content }}", content)

    with open(dest_path, "w") as f:
        f.write(html)
