#!/usr/bin/env python3
"""Gera docs/data/catalog.json e README.md a partir dos arquivos sincronizados do DATASUS."""

from __future__ import annotations

import hashlib
import json
import os
import re
from datetime import datetime, timezone, timedelta
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
DOCS_DATA_DIR = ROOT / "docs" / "data"
CATALOG_PATH = DOCS_DATA_DIR / "catalog.json"
LARGE_FILES_PATH = DOCS_DATA_DIR / "large_files.json"
README_PATH = ROOT / "README.md"

MONTHS_PT = {
    "01": "Janeiro",
    "02": "Fevereiro",
    "03": "Março",
    "04": "Abril",
    "05": "Maio",
    "06": "Junho",
    "07": "Julho",
    "08": "Agosto",
    "09": "Setembro",
    "10": "Outubro",
    "11": "Novembro",
    "12": "Dezembro",
}

CATEGORIES: list[dict[str, str]] = [
    {
        "id": "bpa",
        "name": "BPA",
        "full_name": "Boletim de Produção Ambulatorial (BPAMAG)",
        "group": "SIASUS / Ambulatorial",
        "description": "Programa para captação e processamento da produção ambulatorial (BPA-C e BPA-I).",
        "source": "ftp://ftp.datasus.gov.br/siasus/BPA",
    },
    {
        "id": "sia",
        "name": "SIA / SIABPA",
        "full_name": "Sistema de Informações Ambulatoriais",
        "group": "SIASUS / Ambulatorial",
        "description": "Aplicativo principal do SIA para recepção, consistência e processamento ambulatorial.",
        "source": "ftp://ftp.datasus.gov.br/siasus/SIA",
    },
    {
        "id": "bdsia",
        "name": "BDSIA",
        "full_name": "Base de Dados SIA (Tabelas Nacionais)",
        "group": "SIASUS / Ambulatorial",
        "description": "Tabelas nacionais mensais (procedimentos, CBO, CID-10, habilitações e financiamento).",
        "source": "ftp://ftp.datasus.gov.br/siasus/SIA",
    },
    {
        "id": "apac",
        "name": "APAC",
        "full_name": "Autorização de Procedimentos Ambulatoriais",
        "group": "SIASUS / Ambulatorial",
        "description": "Sistema de captação de APAC magnética para procedimentos de alta complexidade.",
        "source": "ftp://ftp.datasus.gov.br/siasus/APAC",
    },
    {
        "id": "fpo",
        "name": "FPO",
        "full_name": "Ficha de Programação Orçamentária",
        "group": "SIASUS / Ambulatorial",
        "description": "Aplicativo para programação física e orçamentária dos estabelecimentos no SIA.",
        "source": "ftp://ftp.datasus.gov.br/siasus/FPO",
    },
    {
        "id": "raas",
        "name": "RAAS",
        "full_name": "Registro das Ações Ambulatoriais de Saúde",
        "group": "SIASUS / Ambulatorial",
        "description": "Sistema para registro de atenção domiciliar e atenção psicossocial (CAPS).",
        "source": "ftp://ftp.datasus.gov.br/siasus/RAAS",
    },
    {
        "id": "autorizador",
        "name": "Autorizador",
        "full_name": "Autorizador SIA / APAC",
        "group": "SIASUS / Ambulatorial",
        "description": "Módulo autorizador de procedimentos ambulatoriais e emissão de APAC.",
        "source": "ftp://ftp.datasus.gov.br/siasus/autorizador",
    },
    {
        "id": "sisaih01",
        "name": "SISAIH01",
        "full_name": "Captação de AIH (SIHSUS / sishaia)",
        "group": "SIHSUS / Hospitalar",
        "description": "Sistema de captação e digitação de Autorização de Internação Hospitalar (AIH).",
        "source": "ftp://ftp2.datasus.gov.br/public/sistemas/dsweb/SIHD/Programas",
    },
    {
        "id": "sihd2",
        "name": "SIHD2",
        "full_name": "Sistema de Informação Hospitalar Descentralizado",
        "group": "SIHSUS / Hospitalar",
        "description": "Processamento descentralizado das AIHs pelos gestores estaduais e municipais.",
        "source": "ftp://ftp2.datasus.gov.br/public/sistemas/dsweb/SIHD/Programas",
    },
    {
        "id": "sihdts",
        "name": "SIHDTS",
        "full_name": "SIHD Terminal Server",
        "group": "SIHSUS / Hospitalar",
        "description": "Versão Terminal Server do processamento hospitalar SIHD.",
        "source": "ftp://ftp2.datasus.gov.br/public/sistemas/dsweb/SIHD/Programas",
    },
    {
        "id": "cnes",
        "name": "CNES / SCNES",
        "full_name": "Cadastro Nacional de Estabelecimentos de Saúde",
        "group": "CNES",
        "description": "Instaladores, atualizações e tabelas de domínios do SCNES local.",
        "source": "ftp://ftp.datasus.gov.br/cnes/Versoes-Fces-Nacional",
    },
    {
        "id": "ciha",
        "name": "CIHA",
        "full_name": "Comunicação de Informação Hospitalar e Ambulatorial",
        "group": "CIHA",
        "description": "Sistemas CIHA01 (captação) e CIHA02 (processamento) para atendimentos não-SUS.",
        "source": "ftp://ftp.datasus.gov.br/CIHA/downloads",
    },
]

BINARY_EXTS = {".exe", ".zip", ".msi", ".7z", ".rar"}
DOC_EXTS = {".txt", ".pdf", ".doc", ".docx", ".xls", ".xlsx"}


def format_size(num_bytes: int) -> str:
    """Formata bytes em unidade legível."""
    size = float(num_bytes)
    for unit in ("B", "KB", "MB", "GB"):
        if size < 1024 or unit == "GB":
            if unit == "B":
                return f"{int(size)} B"
            return f"{size:.1f} {unit}"
        size /= 1024
    return f"{num_bytes} B"


def sha256_file(path: Path) -> str:
    """Calcula SHA-256 de um arquivo em streaming."""
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def parse_version_label(filename: str) -> str:
    """Extrai competência ou versão legível do nome do arquivo."""
    m = re.search(r"BDSIA(\d{4})(\d{2})([a-z])?", filename, re.IGNORECASE)
    if m:
        year, month, rev = m.groups()
        month_name = MONTHS_PT.get(month, month)
        label = f"{month_name}/{year}"
        if rev:
            label += f" (rev. {rev})"
        return label

    m = re.search(r"SCNES(\d)(\d{2})(\d)", filename, re.IGNORECASE)
    if m:
        major, minor, patch = m.groups()
        kind = "Completa" if "COMPLETA" in filename.upper() else "Atualização" if "ATUALIZACAO" in filename.upper() else ""
        ver = f"v{major}.{minor}.{patch}"
        return f"{ver} ({kind})" if kind else ver

    m = re.search(r"sisaih01_ver(\d{2})(\d{2})", filename, re.IGNORECASE)
    if m:
        return f"v{m.group(1)}.{m.group(2)}"

    m = re.search(r"(?:SIHD2|SIHDTS)_(\d{2})(\d{2})", filename, re.IGNORECASE)
    if m:
        return f"v{m.group(1)}.{m.group(2)}"

    m = re.search(r"V(\d+\.\d+\.\d+\.\d+)", filename, re.IGNORECASE)
    if m:
        return f"v{m.group(1)}"

    m = re.search(r"(?:BPAMAG|SIA|INSTSIA|APACMAG_|Atualiza_|SETUP_|RAAS_|VER)(\d{2})(\d{2})", filename, re.IGNORECASE)
    if m:
        return f"v{m.group(1)}.{m.group(2)}"

    return "—"


def load_large_files() -> list[dict[str, Any]]:
    """Carrega metadados de arquivos >= 95 MB hospedados em GitHub Releases."""
    if not LARGE_FILES_PATH.exists():
        return []
    try:
        data = json.loads(LARGE_FILES_PATH.read_text(encoding="utf-8"))
        return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def collect_catalog(repo_slug: str) -> dict[str, Any]:
    """Coleta todos os arquivos do repositório e de releases grandes."""
    brt = timezone(timedelta(hours=-3))
    now_str = datetime.now(brt).strftime("%Y-%m-%d %H:%M:%S BRT")
    now_date = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    large_entries = load_large_files()
    large_by_cat: dict[str, list[dict[str, Any]]] = {}
    for entry in large_entries:
        cat_id = entry.get("category", "")
        large_by_cat.setdefault(cat_id, []).append(entry)

    categories_out: list[dict[str, Any]] = []
    total_files = 0
    total_bytes = 0

    for cat in CATEGORIES:
        cid = cat["id"]
        cat_dir = ROOT / cid
        files_list: list[dict[str, Any]] = []

        if cat_dir.is_dir():
            for p in sorted(cat_dir.iterdir(), key=lambda x: x.name.lower(), reverse=True):
                if not p.is_file():
                    continue
                ext = p.suffix.lower()
                is_doc = ext in DOC_EXTS
                size_bytes = p.stat().st_size
                rel_path = f"{cid}/{p.name}"
                files_list.append({
                    "name": p.name,
                    "path": rel_path,
                    "size_bytes": size_bytes,
                    "size_human": format_size(size_bytes),
                    "sha256": sha256_file(p),
                    "version": "Documentação" if is_doc else parse_version_label(p.name),
                    "kind": "doc" if is_doc else "installer",
                    "storage": "git",
                    "download_url": f"https://github.com/{repo_slug}/raw/main/{rel_path}",
                })

        for entry in large_by_cat.get(cid, []):
            size_bytes = int(entry.get("size_bytes", 0))
            files_list.append({
                "name": entry["name"],
                "path": f"releases/datasus-large/{entry['name']}",
                "size_bytes": size_bytes,
                "size_human": format_size(size_bytes),
                "sha256": entry.get("sha256", ""),
                "version": parse_version_label(entry["name"]),
                "kind": "installer",
                "storage": "release",
                "download_url": entry["download_url"],
            })

        cat_bytes = sum(f["size_bytes"] for f in files_list)
        total_files += len(files_list)
        total_bytes += cat_bytes

        categories_out.append({
            **cat,
            "file_count": len(files_list),
            "installer_count": sum(1 for f in files_list if f["kind"] == "installer"),
            "total_bytes": cat_bytes,
            "total_human": format_size(cat_bytes),
            "files": files_list,
        })

    return {
        "repository": repo_slug,
        "updated_at": now_str,
        "updated_date": now_date,
        "total_files": total_files,
        "total_bytes": total_bytes,
        "total_human": format_size(total_bytes),
        "categories": categories_out,
    }


def generate_readme(catalog: dict[str, Any]) -> str:
    """Gera o conteúdo completo do README.md."""
    repo = catalog["repository"]
    owner, repo_name = repo.split("/", 1) if "/" in repo else ("FelipeMzero", repo)
    pages_url = f"https://{owner.lower()}.github.io/{repo_name}/"
    badge_date = catalog["updated_date"].replace("-", "--")

    lines: list[str] = [
        f"# 📊 DATASUS — Aplicações e Bases ({repo_name})",
        "",
        f"[![Sync Status](https://github.com/{repo}/actions/workflows/sync-datasus.yml/badge.svg)](https://github.com/{repo}/actions/workflows/sync-datasus.yml)",
        f"[![Última Atualização](https://img.shields.io/badge/última%20atualização-{badge_date}-blue)](https://github.com/{repo}/commits/main)",
        f"[![Portal de Downloads](https://img.shields.io/badge/GitHub%20Pages-Portal%20de%20Downloads-2ea44f)]({pages_url})",
        "",
        f"Repositório automatizado com mirror das aplicações e bases oficiais do **DATASUS** (SIASUS, SIHSUS, CNES e CIHA).",
        "",
        f"🌐 **Portal Web de Downloads (GitHub Pages):** [{pages_url}]({pages_url})",
        "",
        "## 📋 Resumo das Aplicações",
        "",
        "| Sistema | Descrição | Arquivos | Tamanho |",
        "|---------|-----------|----------|---------|",
    ]

    for cat in catalog["categories"]:
        anchor = cat["id"]
        lines.append(
            f"| [**{cat['name']}**](#{anchor}) | {cat['full_name']} | {cat['file_count']} | {cat['total_human']} |"
        )

    lines.append("")

    for cat in catalog["categories"]:
        lines.append(f"## <a id=\"{cat['id']}\"></a>📦 {cat['name']} — {cat['full_name']}")
        lines.append("")
        lines.append(f"> {cat['description']}  ")
        lines.append(f"> **Fonte oficial:** `{cat['source']}` | **Arquivos:** {cat['file_count']} | **Tamanho:** {cat['total_human']}")
        lines.append("")

        if not cat["files"]:
            lines.append("_Nenhum arquivo sincronizado ainda. Execute o workflow `Sync DATASUS SIASUS`._")
            lines.append("")
            continue

        lines.append("| Arquivo | Versão / Competência | Tamanho | Origem | Download |")
        lines.append("|---------|----------------------|---------|--------|----------|")
        for f in cat["files"]:
            origin = "GitHub Release" if f["storage"] == "release" else "Repositório"
            lines.append(
                f"| `{f['name']}` | {f['version']} | {f['size_human']} | {origin} | [⬇️ Download]({f['download_url']}) |"
            )
        lines.append("")

    lines.extend([
        "## 🔄 Atualização Automática",
        "",
        "Este repositório é sincronizado **diariamente às 6h (horário de Brasília)** via GitHub Actions:",
        "- Arquivos menores que **95 MB** são versionados diretamente na branch `main`.",
        "- Arquivos maiores ou iguais a **95 MB** (como o `SCNES*-COMPLETA.ZIP` e `SCNES*-ATUALIZACAO.ZIP`) são publicados automaticamente na Release `datasus-large` e indexados no catálogo.",
        "- O catálogo JSON ([`docs/data/catalog.json`](docs/data/catalog.json)) e este `README.md` são regenerados a cada execução.",
        "",
        "## 💻 Como Usar",
        "",
        "### Pelo Portal Web (Recomendado)",
        f"Acesse [{pages_url}]({pages_url}) para buscar, filtrar por sistema, copiar o SHA-256 e baixar qualquer instalador com um clique.",
        "",
        "### Clone do Repositório (raso)",
        "```bash",
        f"git clone --depth 1 https://github.com/{repo}.git",
        f"cd {repo_name}",
        "```",
        "",
        "### Consulta Programática (JSON)",
        "```bash",
        f"curl -s https://raw.githubusercontent.com/{repo}/main/docs/data/catalog.json | jq .",
        "```",
        "",
        "## ⚖️ Licença e Dados Públicos",
        "",
        "Os aplicativos e bases são de **domínio público**, mantidos pelo Ministério da Saúde / DATASUS.",
        "Este repositório apenas espelha e organiza o acesso aos arquivos oficiais.",
        "",
        "---",
        "",
        "<div align=\"center\">",
        "",
        f"**🤖 Atualizado automaticamente** | Última execução: {catalog['updated_at']}",
        "",
        f"📦 Total catalogado: {catalog['total_files']} arquivos ({catalog['total_human']})",
        "",
        "</div>",
        "",
    ])

    return "\n".join(lines)


def main() -> None:
    repo_slug = os.environ.get("GITHUB_REPOSITORY", "FelipeMzero/SIASUS")
    DOCS_DATA_DIR.mkdir(parents=True, exist_ok=True)

    catalog = collect_catalog(repo_slug)
    CATALOG_PATH.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    README_PATH.write_text(generate_readme(catalog), encoding="utf-8")
    print(f"Catálogo gerado: {catalog['total_files']} arquivos ({catalog['total_human']})")


if __name__ == "__main__":
    main()
