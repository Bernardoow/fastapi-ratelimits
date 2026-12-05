import os
from pathlib import Path

base_url = os.environ["READTHEDOCS_CANONICAL_URL"].rstrip("/") + "/"

github_url = "https://bernardoow.github.io/fastapi-ratelimits/"

for filename in ("zensical.toml", "zensical.pt-br.toml"):
    path = Path(filename)
    content = path.read_text(encoding="utf-8")

    content = content.replace(github_url, base_url)
    content = content.replace('"/fastapi-ratelimits/', f'"{base_url}')

    path.write_text(content, encoding="utf-8")
