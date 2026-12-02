import sys

from html_generator import generate_pages_recursive
from utils import copy_contents


def main():
    args = sys.argv
    basepath = "/" if len(args) <= 1 else args[1]

    dest = "docs"
    copy_contents("static", dest)
    generate_pages_recursive("content", "template.html", dest, basepath)

if __name__ == "__main__":
    main()
