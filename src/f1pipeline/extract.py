"""Extração: sincroniza o repositório aberto F1DB (CC BY 4.0) em data/raw/f1db.

O F1DB publica uma nova versão depois de cada corrida. Para atualizar os dados
basta rodar o pipeline de novo: o clone raso é atualizado para o commit mais recente.
"""
from __future__ import annotations

import os
import subprocess
from pathlib import Path

from .config import F1DB_URL, RAW_DIR


def _git(*args: str, cwd: Path | None = None) -> str:
    env = {**os.environ, "GIT_LFS_SKIP_SMUDGE": "1"}  # só precisamos dos YAML
    done = subprocess.run(["git", *args], cwd=cwd, env=env, check=True,
                          capture_output=True, text=True)
    return done.stdout.strip()


def read_manifest(raw_dir: Path = RAW_DIR) -> dict:
    """Identifica exatamente qual versão da fonte foi usada (proveniência)."""
    commit, date, subject = _git("log", "-1", "--format=%H%n%cs%n%s", cwd=raw_dir).splitlines()
    return {"source": F1DB_URL, "license": "CC BY 4.0",
            "commit": commit, "commit_date": date, "release": subject.replace("release: ", "")}


def latest_release_tag(year: int) -> str | None:
    """Maior tag de versão estável do ano (ex.: v2026.23.0), ignorando pré-lançamentos."""
    out = _git("ls-remote", "--tags", "--refs", F1DB_URL, f"refs/tags/v{year}.*")
    versions = []
    for line in out.splitlines():
        tag = line.split("refs/tags/")[-1]
        parts = tag[1:].split(".")
        if len(parts) == 3 and all(p.isdigit() for p in parts):
            versions.append((tuple(int(p) for p in parts), tag))
    return max(versions)[1] if versions else None


def sync_f1db(raw_dir: Path = RAW_DIR, year: int | None = None) -> dict:
    """Clona (primeira vez) ou atualiza (demais vezes) o F1DB e devolve o manifesto.

    Com `year`, usa a última versão publicada daquele ano (tag), e não o commit mais
    recente do repositório, que pode já conter mudanças da temporada seguinte.
    """
    raw_dir = Path(raw_dir)
    ref = (latest_release_tag(year) if year else None) or "HEAD"
    if not (raw_dir / ".git").exists():
        raw_dir.parent.mkdir(parents=True, exist_ok=True)
        _git("clone", "--depth", "1", F1DB_URL, str(raw_dir))
    _git("fetch", "--depth", "1", "origin", ref if ref == "HEAD" else f"refs/tags/{ref}", cwd=raw_dir)
    _git("reset", "--hard", "FETCH_HEAD", cwd=raw_dir)
    return read_manifest(raw_dir)
