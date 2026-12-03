"""Remove README entries whose project URLs return HTTP 404 twice."""

import re
import time
from concurrent.futures import ThreadPoolExecutor
from http.client import HTTPException
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


ENTRY = re.compile(r"^- \*\*\[[^\n]+?\]\((https?://[^\s)]+)\)\*\* — ")


def status(url):
    request = Request(url, headers={"User-Agent": "awesome-infra link checker"})
    try:
        with urlopen(request, timeout=15) as response:
            return response.status
    except HTTPError as error:
        error.close()
        return error.code
    except (URLError, OSError, HTTPException, ValueError):
        return 0


def confirmed_missing(urls):
    with ThreadPoolExecutor(max_workers=5) as pool:
        def check(batch):
            missing = []
            for url, code in zip(batch, pool.map(status, batch)):
                if code == 404:
                    missing.append(url)
                elif not (200 <= code < 400):
                    print(f"保留 {url}（{code or '连接失败'}）")
            return missing

        candidates = check(urls)
        if candidates:
            time.sleep(5)
        return set(check(candidates))


def main():
    readme = Path("README.md")
    lines = readme.read_bytes().decode().splitlines(keepends=True)
    entries = {i: match[1] for i, line in enumerate(lines) if (match := ENTRY.match(line))}
    if not entries:
        raise ValueError("README.md 中没有找到项目记录，请检查条目格式。")
    urls = sorted(set(entries.values()))
    missing = confirmed_missing(urls)
    print(f"已检查 {len(urls)} 个项目地址，确认 {len(missing)} 个返回 404。")
    if missing:
        content = "".join(line for i, line in enumerate(lines) if entries.get(i) not in missing)
        readme.write_bytes(content.encode())


if __name__ == "__main__":
    main()
