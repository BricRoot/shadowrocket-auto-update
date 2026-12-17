from pathlib import Path
from urllib.request import Request, urlopen

SOURCE_URL = (
    "https://raw.githubusercontent.com/"
    "Johnshall/Shadowrocket-ADBlock-Rules-Forever/"
    "release/lazy.conf"
)

ROOT = Path(__file__).resolve().parent


def download(url: str) -> str:
    request = Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urlopen(request, timeout=30) as response:
        return response.read().decode("utf-8-sig")


def read_custom_lines(filename: str) -> list[str]:
    path = ROOT / filename
    if not path.exists():
        raise FileNotFoundError(f"找不到文件：{filename}")

    return [
        line.rstrip()
        for line in path.read_text(encoding="utf-8-sig").splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    ]


def insert_after_section(
    config_lines: list[str],
    section: str,
    custom_lines: list[str],
) -> list[str]:
    matches = [
        index
        for index, line in enumerate(config_lines)
        if line.strip().lower() == section.lower()
    ]

    if len(matches) != 1:
        raise ValueError(
            f"预期在远程配置中找到一个 {section} 区块，实际找到 {len(matches)} 个"
        )

    if custom_lines:
        config_lines[matches[0] + 1:matches[0] + 1] = custom_lines

    return config_lines


def main() -> None:
    print("正在获取最新 lazy.conf……")
    config = download(SOURCE_URL)
    lines = config.splitlines()

    print("正在读取自定义策略组……")
    groups = read_custom_lines("proxygroup.txt")

    print("正在读取自定义规则……")
    rules = read_custom_lines("rule.txt")

    print("正在插入 [Proxy Group]……")
    lines = insert_after_section(lines, "[Proxy Group]", groups)

    print("正在插入 [Rule]……")
    lines = insert_after_section(lines, "[Rule]", rules)

    output = "\n".join(lines) + "\n"
    (ROOT / "lazy.conf").write_text(output, encoding="utf-8")

    print("lazy.conf 更新完成！")
    print(f"新增策略组：{len(groups)} 条")
    print(f"新增规则：{len(rules)} 条")


if __name__ == "__main__":
    main()
