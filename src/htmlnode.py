from __future__ import annotations

str_or_none = str | None

class HTMLNode:
    def __init__(
        self,
        tag: str_or_none = None,
        value: str_or_none = None,
        children: list[HTMLNode] | None = None,
        props: dict[str, str]| None = None,
    ) -> None:
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError

    def props_to_html(self) -> str:
        if not self.props:
            return ""
        return " " + " ".join([f'{k}="{v}"' for k,v in self.props.items()])

    def __repr__(self) -> str:
        return f"HTMLNode(tag={self.tag}, value={self.value}, children={self.children}, props={self.props})"


class LeafNode(HTMLNode):
    def __init__(self, tag: str_or_none, value: str_or_none, props: dict[str, str] | None = None) -> None:
        super().__init__(tag, value, None, props)

    def to_html(self) -> str:
        if self.value is None:
            raise ValueError("All leaf nodes must have a value!")
        if self.tag is None:
            return self.value

        start = f"<{self.tag}{self.props_to_html()}>"
        end = f"</{self.tag}>"
        return start + self.value + end

    def __repr__(self) -> str:
        return f"LeafNode(tag={self.tag}, value={self.value}, props={self.props})"


class ParentNode(HTMLNode):
    def __init__(self, tag: str_or_none, children: list[HTMLNode] | None, props: dict[str, str] | None = None) -> None:
        super().__init__(tag, None, children, props)

    def to_html(self) -> str:
        if self.tag is None:
            raise ValueError("Parent node must have a tag!")
        if self.children is None:
            raise ValueError("Parent node must have children!")

        final_html = ""
        for child in self.children:
            final_html += child.to_html()
        return f"<{self.tag}>{final_html}</{self.tag}>"
