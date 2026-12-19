"""我的第一个 GitHub 练习项目。"""


def greet(name: str = "GitHub") -> str:
    return f"Hello, {name}! 我成功把代码 push 上去了 🎉"


if __name__ == "__main__":
    print(greet())
    print(greet("hlyanhgua"))
