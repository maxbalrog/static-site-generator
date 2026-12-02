import re
from enum import Enum


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


def markdown_to_blocks(markdown: str) -> list[str]:
    blocks = markdown.split("\n\n")
    blocks = [block.strip() for block in blocks if block != ""]
    return blocks


def block_to_block_type(block: str) -> BlockType:
    pattern_to_blocktype = {
        r"^#{1,6}.*?": BlockType.HEADING,
        r"^```\n([\s\S]+)```": BlockType.CODE,
        r"^>(.*)$": BlockType.QUOTE,
        r"^-[ ]+(.*)$": BlockType.UNORDERED_LIST,
        r"^(\d+)\.[ ]+.*$": BlockType.ORDERED_LIST,
    }
    multiline_patterns = (BlockType.QUOTE, BlockType.UNORDERED_LIST, BlockType.ORDERED_LIST)

    for pattern,block_type in pattern_to_blocktype.items():
        flag = re.MULTILINE if block_type in multiline_patterns else 0
        matches = re.findall(pattern, block, flag)
        if matches:
             # test ordered list separately because list numbers should go in order
            if block_type == BlockType.ORDERED_LIST:
                list_numbers = [int(match) for match in matches]
                expected_numbers = list(range(1,len(list_numbers)+1))
                if list_numbers != expected_numbers:
                    return BlockType.PARAGRAPH
            return block_type

    return BlockType.PARAGRAPH
