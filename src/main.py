from textnode import TextNode, TextType
from utils import copy_contents


def main():
    src = "static"
    dst = "public"
    copy_contents(src, dst)


if __name__ == "__main__":
    main()
