from html_generator import generate_pages_recursive
from utils import copy_contents


def main():
    src = "static"
    dst = "public"
    copy_contents(src, dst)

    generate_pages_recursive("content", "template.html", "public")

if __name__ == "__main__":
    main()
