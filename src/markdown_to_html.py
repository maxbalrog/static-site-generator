import re

from htmlnode import HTMLNode, LeafNode, ParentNode
from markdown_blocks import BlockType, block_to_block_type, markdown_to_blocks
from markdown_parser import text_to_textnodes
from textnode import text_node_to_html_node


def parse_heading_tag(heading: str) -> tuple[str, str]:
    pattern = r"^(#+)"
    matches = re.findall(pattern, heading)
    heading_idx = len(matches[0])
    new_heading = heading.replace("#", "").strip()
    return f"h{heading_idx}", new_heading


def parse_quote(quote: str) -> str:
    text = quote.replace(">", "").strip()
    return text


def parse_unordered_list(text: str) -> list[str]:
    list_items = re.findall(r"^- (.+)$", text, re.MULTILINE)
    return list_items


def parse_ordered_list(text: str) -> list[str]:
    list_items = re.findall(r"^\d+. (.+)$", text, re.MULTILINE)
    return list_items


def parse_code(text: str) -> str:
    text = text.strip(" ").strip("\n")
    code = re.findall(r"^```\n([\s\S]+)```$", text)
    return code[0]


def block_to_htmltag(block: str) -> str:
    block_type = block_to_block_type(block)
    match block_type:
        case BlockType.PARAGRAPH:
            return "p"
        case BlockType.HEADING:
            tag, _ = parse_heading_tag(block)
            return tag
        case BlockType.QUOTE:
            return "blockquote"
        case BlockType.UNORDERED_LIST:
            return "ul"
        case BlockType.ORDERED_LIST:
            return "ol"
        case BlockType.CODE:
            return "code"


def text_to_children(block: str) -> list[HTMLNode]:
    textnodes, list_textnodes = [], []
    block_type = block_to_block_type(block)
    match block_type:
        case BlockType.PARAGRAPH:
            textnodes = text_to_textnodes(block.replace("\n", " "))
        case BlockType.HEADING:
            _, text = parse_heading_tag(block)
            textnodes = text_to_textnodes(text)
        case BlockType.QUOTE:
            text = parse_quote(block)
            textnodes = text_to_textnodes(text)
        case BlockType.UNORDERED_LIST:
            list_items = parse_unordered_list(block)
            list_textnodes = [text_to_textnodes(list_item) for list_item in list_items]
        case BlockType.ORDERED_LIST:
            list_items = parse_ordered_list(block)
            list_textnodes = [text_to_textnodes(list_item) for list_item in list_items]

    if textnodes:
        html_nodes = [text_node_to_html_node(textnode) for textnode in textnodes]
    if list_textnodes:
        html_nodes = []
        for textnodes in list_textnodes:
            children_nodes = [text_node_to_html_node(textnode) for textnode in textnodes]
            parent_node = ParentNode("li", children_nodes)
            html_nodes.append(parent_node)

    return html_nodes


def markdown_to_html_node(markdown: str) -> HTMLNode:
    html_children = []
    markdown_blocks = markdown_to_blocks(markdown)

    for block in markdown_blocks:
        parent_tag = block_to_htmltag(block)
        if parent_tag != "code":
            children = text_to_children(block)
            parent = ParentNode(parent_tag, children)
            html_children.append(parent)
        else:
            code_text = parse_code(block)
            code_node = LeafNode(parent_tag, code_text, None)
            parent = ParentNode("pre", [code_node])
            html_children.append(parent)


    html_parent = ParentNode("div", html_children)
    return html_parent
