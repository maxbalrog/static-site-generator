from html_generator import generate_page
from utils import copy_contents


def main():
    src = "static"
    dst = "public"
    copy_contents(src, dst)

    generate_page("content/index.md", "template.html", "public/index.html")

if __name__ == "__main__":
    main()
