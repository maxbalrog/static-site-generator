import re

from textnode import TextNode, TextType


def extract_title(markdown: str) -> str:
    titles = re.findall(r"^# (.+)\n", markdown)
    if len(titles) == 0:
        raise ValueError("No title found in the given markdown!")
    elif len(titles) > 1:
        raise ValueError("Several h1 headers detected in the markdown!")
    else:
       return titles[0].strip()


def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type is TextType.TEXT:
            text = old_node.text
            # if the whole text is surrounded by delimiters
            if text.startswith(delimiter) and text.endswith(delimiter):
                new_nodes.append(
                    TextNode(
                        text.strip(delimiter),
                        text_type
                    )
                )
            else:
                split_text = text.split(delimiter)
                if len(split_text) % 2 == 1:
                    # delimited part should be in the middle
                    for i,text_part in enumerate(split_text):
                        if text_part != "":
                            new_nodes.append(
                                TextNode(
                                    text_part,
                                    text_type if i % 2 == 1 else TextType.TEXT
                                )
                            )
                else:
                    raise ValueError(f"Only the starting delimiter {delimiter} is present but not the closing one!")
        else:
            new_nodes.append(old_node)
    return new_nodes


def extract_markdown_images(text: str) -> list[tuple[str,str]]:
    matches = re.findall(r"!\[(.*?)\]\((.*?)\)", text)
    return matches


def extract_markdown_links(text: str) -> list[tuple[str,str]]:
    matches = re.findall(r"\[(.*?)\]\((.*?)\)", text)
    return matches


def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for old_node in old_nodes:
        text = old_node.text
        images = extract_markdown_images(text)
        if images:
            for image in images:
                image_str = f"![{image[0]}]({image[1]})"
                text_left, text_right = text.split(image_str)

                if text_left != "":
                    new_nodes.append(
                        TextNode(
                            text_left,
                            TextType.TEXT
                        )
                    )
                new_nodes.append(
                    TextNode(
                        image[0],
                        TextType.IMAGE,
                        image[1]
                    )
                )
                text = text_right

            if text_right != "":
                new_nodes.append(
                    TextNode(
                        text_right,
                        TextType.TEXT
                    )
                )
        else:
            new_nodes.append(old_node)
    return new_nodes


def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes = []
    for old_node in old_nodes:
        text = old_node.text
        links = extract_markdown_links(text)
        if links:
            for link in links:
                link_str = f"[{link[0]}]({link[1]})"
                text_left, text_right = text.split(link_str)

                if text_left != "":
                    new_nodes.append(
                        TextNode(
                            text_left,
                            TextType.TEXT
                        )
                    )
                new_nodes.append(
                    TextNode(
                        link[0],
                        TextType.LINK,
                        link[1]
                    )
                )
                text = text_right

            if text_right != "":
                new_nodes.append(
                    TextNode(
                        text_right,
                        TextType.TEXT
                    )
                )
        else:
            new_nodes.append(old_node)
    return new_nodes


def text_to_textnodes(text: str) -> list[TextNode]:
    nodes = [
        TextNode(text, TextType.TEXT)
    ]
    # parse images and links
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)


    # parse possible text delimiters
    delimiters = [
        ("**", TextType.BOLD),
        ("_", TextType.ITALIC),
        ("`", TextType.CODE),
    ]
    for delimiter,text_type in delimiters:
        nodes = split_nodes_delimiter(nodes, delimiter, text_type)
    return nodes
