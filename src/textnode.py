from __future__ import annotations

from enum import Enum

from htmlnode import LeafNode


class TextType(Enum):
    TEXT = "text"
    BOLD = "bold"
    ITALIC = "italic"
    CODE = "code"
    LINK = "link"
    IMAGE = "image"


class TextNode:
    def __init__(self, text: str, text_type: TextType, url: str | None = None) -> None:
        self.text = text
        self.text_type = text_type
        self.url = url

    def __eq__(self, other) -> bool:
        return (
            self.text == other.text and
            self.text_type == other.text_type and
            self.url == other.url
        )

    def __repr__(self) -> str:
        return f"TextNode({self.text}, {self.text_type.value}, {self.url})"


def text_node_to_html_node(text_node: TextNode) -> LeafNode:
    props = None
    match text_node.text_type:
        case TextType.TEXT:
            tag = None
            text = text_node.text
        case TextType.BOLD:
            tag = "b"
            text = text_node.text
        case TextType.ITALIC:
            tag = "i"
            text = text_node.text
        case TextType.CODE:
            tag = "code"
            text = text_node.text
        case TextType.LINK:
            tag = "a"
            text = text_node.text
            props = {"href": text_node.url}
        case TextType.IMAGE:
            tag = "img"
            text = ""
            props = {"src": text_node.url, "alt": text_node.text}
        case _:
            raise ValueError("Incorrect text type!")

    node = LeafNode(tag, text, props)
    return node
