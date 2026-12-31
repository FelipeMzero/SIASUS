#!/usr/bin/env bash
set -euo pipefail

# Sincroniza aplicativos e bases do DATASUS (FTP) para o repositório local
# e publica arquivos >= 95 MB no GitHub Releases (tag: datasus-large).

REPO="${GITHUB_REPOSITORY:-FelipeMzero/SIASUS}"
RELEASE_TAG="datasus-large"
MAX_GIT_BYTES=99614720 # 95 MB (limite do GitHub é 100 MB)

lftp_list() {
  local host="$1"
  local remote_dir="$2"
  local pattern="$3"
  lftp -c "
    set ftp:ssl-allow no;
    set net:timeout 25;
    set net:max-retries 3;
    set net:reconnect-interval-base 3;
    open ftp://anonymous:@${host};
    cd \"${remote_dir}\";
    cls -1 ${pattern}
  " 2>/dev/null | tr -d '\r' | grep -v '^$' | sort -V || true
}

lftp_get() {
  local host="$1"
  local remote_dir="$2"
  local filename="$3"
  local local_dir="$4"
  lftp -c "
    set ftp:ssl-allow no;
    set net:timeout 30;
    set net:max-retries 3;
    set net:reconnect-interval-base 5;
    open ftp://anonymous:@${host};
    cd \"${remote_dir}\";
    lcd \"${local_dir}\";
    get -c \"${filename}\"
  "
}

sync_pattern() {
  local host="$1"
  local remote_dir="$2"
  local local_dir="$3"
  local pattern="$4"
  local keep_n="$5"

  mkdir -p "$local_dir"
  echo "🔎 [$local_dir] Listando $pattern em ftp://$host$remote_dir ..."

  local list_file="/tmp/list_${local_dir}_$(echo "$pattern" | tr -cd '[:alnum:]').txt"
  lftp_list "$host" "$remote_dir" "$pattern" | tail -n "$keep_n" > "$list_file"

  if [ ! -s "$list_file" ]; then
    echo "⚠️  Nenhum arquivo encontrado para $pattern em $remote_dir"
    return 0
  fi

  while IFS= read -r arquivo; do
    [ -z "$arquivo" ] && continue
    if [ -f "$local_dir/$arquivo" ]; then
      echo "✅ Já existe: $local_dir/$arquivo"
    else
      echo "⬇️  Baixando: $local_dir/$arquivo"
      lftp_get "$host" "$remote_dir" "$arquivo" "$local_dir" || echo "⚠️  Falha ao baixar $arquivo"
    fi
  done < "$list_file"
}

prune_dir() {
  local local_dir="$1"
  local glob_pattern="$2"
  local keep_list_file="$3"

  [ -d "$local_dir" ] || return 0
  for f in "$local_dir"/$glob_pattern; do
    [ -f "$f" ] || continue
    local base
    base="$(basename "$f")"
    if ! grep -Fxq "$base" "$keep_list_file"; then
      echo "🗑️  Removendo antigo: $f"
      rm -f "$f"
    fi
  done
}

sync_doc() {
  local host="$1"
  local remote_dir="$2"
  local local_dir="$3"
  shift 3
  mkdir -p "$local_dir"
  for doc in "$@"; do
    if [ ! -f "$local_dir/$doc" ]; then
      lftp_get "$host" "$remote_dir" "$doc" "$local_dir" || echo "ℹ️  Doc opcional indisponível: $doc"
    fi
  done
}

# 1. BPA
sync_pattern "ftp.datasus.gov.br" "/siasus/BPA" "bpa" "BPAMAG*.exe" 6
prune_dir "bpa" "BPAMAG*.exe" "/tmp/list_bpa_BPAMAGexe.txt"
sync_doc "ftp.datasus.gov.br" "/siasus/BPA" "bpa" "BPA_LEIAME.txt" "Layout_Exportacao_BPA.pdf"

# 2. SIA / SIABPA
sync_pattern "ftp.datasus.gov.br" "/siasus/SIA" "sia" "SIA*.exe" 3
sync_pattern "ftp.datasus.gov.br" "/siasus/SIA" "sia" "INSTSIA*.exe" 2
cat /tmp/list_sia_SIAexe.txt /tmp/list_sia_INSTSIAexe.txt > /tmp/keep_sia.txt 2>/dev/null || true
prune_dir "sia" "*.exe" "/tmp/keep_sia.txt"
sync_doc "ftp.datasus.gov.br" "/siasus/SIA" "sia" "INSTALA.TXT" "LERNOTAS.TXT" "versaominima.txt"

# 3. BDSIA
sync_pattern "ftp.datasus.gov.br" "/siasus/SIA" "bdsia" "BDSIA*.exe" 6
prune_dir "bdsia" "BDSIA*.exe" "/tmp/list_bdsia_BDSIAexe.txt"
sync_doc "ftp.datasus.gov.br" "/siasus/SIA" "bdsia" "BDNOTAS.TXT" "LERNOTAS.TXT"

# 4. APAC
sync_pattern "ftp.datasus.gov.br" "/siasus/APAC" "apac" "APACMAG_*.exe" 3
prune_dir "apac" "APACMAG_*.exe" "/tmp/list_apac_APACMAGexe.txt"
sync_doc "ftp.datasus.gov.br" "/siasus/APAC" "apac" "LERNOTAS.TXT" "layout_Exportacao_APAC.pdf"

# 5. FPO
sync_pattern "ftp.datasus.gov.br" "/siasus/FPO" "fpo" "FPOMAG_Instalador_*.exe" 1
sync_pattern "ftp.datasus.gov.br" "/siasus/FPO" "fpo" "FPOMAG_Atualiza_*.exe" 3
cat /tmp/list_fpo_FPOMAGInstaladorexe.txt /tmp/list_fpo_FPOMAGAtualizaexe.txt > /tmp/keep_fpo.txt 2>/dev/null || true
prune_dir "fpo" "*.exe" "/tmp/keep_fpo.txt"
sync_doc "ftp.datasus.gov.br" "/siasus/FPO" "fpo" "FPO_Leiame.txt"

# 6. RAAS
sync_pattern "ftp.datasus.gov.br" "/siasus/RAAS" "raas" "RAAS3_SETUP_*.exe" 1
sync_pattern "ftp.datasus.gov.br" "/siasus/RAAS" "raas" "RAAS3_ATUALIZA_*.exe" 2
sync_pattern "ftp.datasus.gov.br" "/siasus/RAAS" "raas" "RAAS_*.exe" 1
sync_pattern "ftp.datasus.gov.br" "/siasus/RAAS" "raas" "RAS_Mob_DESK_V*.exe" 1
cat /tmp/list_raas_*.txt > /tmp/keep_raas.txt 2>/dev/null || true
prune_dir "raas" "*.exe" "/tmp/keep_raas.txt"
sync_doc "ftp.datasus.gov.br" "/siasus/RAAS" "raas" "raas_leiame.txt" "lerNotas.txt" "Layout_Exportacao_RAAS.pdf"

# 7. Autorizador
sync_pattern "ftp.datasus.gov.br" "/siasus/autorizador" "autorizador" "AUTORIZADOR_SETUP.exe" 1
sync_pattern "ftp.datasus.gov.br" "/siasus/autorizador" "autorizador" "AUTORIZADOR_VER*.exe" 2
cat /tmp/list_autorizador_*.txt > /tmp/keep_autorizador.txt 2>/dev/null || true
prune_dir "autorizador" "*.exe" "/tmp/keep_autorizador.txt"
sync_doc "ftp.datasus.gov.br" "/siasus/autorizador" "autorizador" "Autorizador_Leiame.txt" "Layout_Importacao_Autorizador.pdf"

# 8. SISAIH01 (SIHSUS / sishaia)
sync_pattern "ftp2.datasus.gov.br" "/public/sistemas/dsweb/SIHD/Programas" "sisaih01" "sisaih01_ver*.exe" 3
prune_dir "sisaih01" "sisaih01_ver*.exe" "/tmp/list_sisaih01_sisaih01verexe.txt"

# 9. SIHD2
sync_pattern "ftp2.datasus.gov.br" "/public/sistemas/dsweb/SIHD/Programas" "sihd2" "SIHD2_*.exe" 3
prune_dir "sihd2" "SIHD2_*.exe" "/tmp/list_sihd2_SIHD2exe.txt"

# 10. SIHDTS
sync_pattern "ftp2.datasus.gov.br" "/public/sistemas/dsweb/SIHD/Programas" "sihdts" "SIHDTS_*.exe" 2
prune_dir "sihdts" "SIHDTS_*.exe" "/tmp/list_sihdts_SIHDTSexe.txt"

# 11. CNES / SCNES
sync_pattern "ftp.datasus.gov.br" "/cnes/Versoes-Fces-Nacional" "cnes" "SCNES*-COMPLETA.ZIP" 1
sync_pattern "ftp.datasus.gov.br" "/cnes/Versoes-Fces-Nacional" "cnes" "SCNES*-ATUALIZACAO.ZIP" 2
sync_pattern "ftp.datasus.gov.br" "/cnes/Versoes-Fces-Nacional" "cnes" "SCNES_DOMINIOS.ZIP" 1
cat /tmp/list_cnes_*.txt > /tmp/keep_cnes.txt 2>/dev/null || true
prune_dir "cnes" "*.ZIP" "/tmp/keep_cnes.txt"

# 12. CIHA
sync_pattern "ftp.datasus.gov.br" "/CIHA/downloads/CIHA01" "ciha" "InstaladorCIHA01*.zip" 2
sync_pattern "ftp.datasus.gov.br" "/CIHA/downloads/CIHA02" "ciha" "InstaladorCIHA02*.zip" 2
cat /tmp/list_ciha_*.txt > /tmp/keep_ciha.txt 2>/dev/null || true
prune_dir "ciha" "*.zip" "/tmp/keep_ciha.txt"

# Trata arquivos >= 95 MB via GitHub Releases para não violar o limite de 100 MB do Git
mkdir -p docs/data
LARGE_JSON="docs/data/large_files.json"
echo "[]" > "$LARGE_JSON"

ensure_release() {
  if ! gh release view "$RELEASE_TAG" >/dev/null 2>&1; then
    gh release create "$RELEASE_TAG" \
      --title "DATASUS — Instaladores Grandes (>= 95 MB)" \
      --notes "Instaladores oficiais do DATASUS que excedem o limite de 100 MB do Git (ex: SCNES Completa/Atualização)."
  fi
}

for dir in bpa sia bdsia apac fpo raas autorizador sisaih01 sihd2 sihdts cnes ciha; do
  [ -d "$dir" ] || continue
  for f in "$dir"/*; do
    [ -f "$f" ] || continue
    size_bytes=$(stat -c%s "$f")
    if [ "$size_bytes" -ge "$MAX_GIT_BYTES" ]; then
      base=$(basename "$f")
      sha=$(sha256sum "$f" | awk '{print $1}')
      dl_url="https://github.com/${REPO}/releases/download/${RELEASE_TAG}/${base}"
      echo "📦 Arquivo >= 95 MB ($base: $size_bytes bytes) -> enviando para Release $RELEASE_TAG..."

      if command -v gh >/dev/null 2>&1 && [ -n "${GH_TOKEN:-${GITHUB_TOKEN:-}}" ]; then
        ensure_release
        gh release upload "$RELEASE_TAG" "$f" --clobber
      else
        echo "⚠️  GH_TOKEN ausente; pulando upload de release para $base"
      fi

      python3 - "$LARGE_JSON" "$dir" "$base" "$size_bytes" "$sha" "$dl_url" <<'PY'
import json, sys
path, cat, name, size, sha, url = sys.argv[1:]
data = json.loads(open(path, encoding="utf-8").read())
data.append({
    "category": cat,
    "name": name,
    "size_bytes": int(size),
    "sha256": sha,
    "download_url": url,
})
open(path, "w", encoding="utf-8").write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
PY
      rm -f "$f"
    fi
  done
done

echo "✅ Sincronização concluída."
