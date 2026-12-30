# 📊 DATASUS — Aplicações e Bases (SIASUS)

[![Sync Status](https://github.com/FelipeMzero/SIASUS/actions/workflows/sync-datasus.yml/badge.svg)](https://github.com/FelipeMzero/SIASUS/actions/workflows/sync-datasus.yml)
[![Última Atualização](https://img.shields.io/badge/última%20atualização-2026--12--30-blue)](https://github.com/FelipeMzero/SIASUS/commits/main)
[![Portal de Downloads](https://img.shields.io/badge/GitHub%20Pages-Portal%20de%20Downloads-2ea44f)](https://felipemzero.github.io/SIASUS/)

Repositório automatizado com mirror das aplicações e bases oficiais do **DATASUS** (SIASUS, SIHSUS, CNES e CIHA).

🌐 **Portal Web de Downloads (GitHub Pages):** [https://felipemzero.github.io/SIASUS/](https://felipemzero.github.io/SIASUS/)

## 📋 Resumo das Aplicações

| Sistema | Descrição | Arquivos | Tamanho |
|---------|-----------|----------|---------|
| [**BPA**](#bpa) | Boletim de Produção Ambulatorial (BPAMAG) | 2 | 7.5 MB |
| [**SIA / SIABPA**](#sia) | Sistema de Informações Ambulatoriais | 0 | 0 B |
| [**BDSIA**](#bdsia) | Base de Dados SIA (Tabelas Nacionais) | 8 | 58.2 MB |
| [**APAC**](#apac) | Autorização de Procedimentos Ambulatoriais | 0 | 0 B |
| [**FPO**](#fpo) | Ficha de Programação Orçamentária | 0 | 0 B |
| [**RAAS**](#raas) | Registro das Ações Ambulatoriais de Saúde | 0 | 0 B |
| [**Autorizador**](#autorizador) | Autorizador SIA / APAC | 0 | 0 B |
| [**SISAIH01**](#sisaih01) | Captação de AIH (SIHSUS / sishaia) | 0 | 0 B |
| [**SIHD2**](#sihd2) | Sistema de Informação Hospitalar Descentralizado | 0 | 0 B |
| [**SIHDTS**](#sihdts) | SIHD Terminal Server | 0 | 0 B |
| [**CNES / SCNES**](#cnes) | Cadastro Nacional de Estabelecimentos de Saúde | 0 | 0 B |
| [**CIHA**](#ciha) | Comunicação de Informação Hospitalar e Ambulatorial | 0 | 0 B |

## <a id="bpa"></a>📦 BPA — Boletim de Produção Ambulatorial (BPAMAG)

> Programa para captação e processamento da produção ambulatorial (BPA-C e BPA-I).  
> **Fonte oficial:** `ftp://ftp.datasus.gov.br/siasus/BPA` | **Arquivos:** 2 | **Tamanho:** 7.5 MB

| Arquivo | Versão / Competência | Tamanho | Origem | Download |
|---------|----------------------|---------|--------|----------|
| `BPAMAG0501.exe` | v05.01 | 7.4 MB | Repositório | [⬇️ Download](https://github.com/FelipeMzero/SIASUS/raw/main/bpa/BPAMAG0501.exe) |
| `BPA_LEIAME.txt` | Documentação | 64.4 KB | Repositório | [⬇️ Download](https://github.com/FelipeMzero/SIASUS/raw/main/bpa/BPA_LEIAME.txt) |

## <a id="sia"></a>📦 SIA / SIABPA — Sistema de Informações Ambulatoriais

> Aplicativo principal do SIA para recepção, consistência e processamento ambulatorial.  
> **Fonte oficial:** `ftp://ftp.datasus.gov.br/siasus/SIA` | **Arquivos:** 0 | **Tamanho:** 0 B

_Nenhum arquivo sincronizado ainda. Execute o workflow `Sync DATASUS SIASUS`._

## <a id="bdsia"></a>📦 BDSIA — Base de Dados SIA (Tabelas Nacionais)

> Tabelas nacionais mensais (procedimentos, CBO, CID-10, habilitações e financiamento).  
> **Fonte oficial:** `ftp://ftp.datasus.gov.br/siasus/SIA` | **Arquivos:** 8 | **Tamanho:** 58.2 MB

| Arquivo | Versão / Competência | Tamanho | Origem | Download |
|---------|----------------------|---------|--------|----------|
| `LERNOTAS.TXT` | Documentação | 158.9 KB | Repositório | [⬇️ Download](https://github.com/FelipeMzero/SIASUS/raw/main/bdsia/LERNOTAS.TXT) |
| `BDSIA202612a.exe` | Dezembro/2026 (rev. a) | 9.8 MB | Repositório | [⬇️ Download](https://github.com/FelipeMzero/SIASUS/raw/main/bdsia/BDSIA202612a.exe) |
| `BDSIA202611d.exe` | Novembro/2026 (rev. d) | 9.8 MB | Repositório | [⬇️ Download](https://github.com/FelipeMzero/SIASUS/raw/main/bdsia/BDSIA202611d.exe) |
| `BDSIA202611c.exe` | Novembro/2026 (rev. c) | 9.8 MB | Repositório | [⬇️ Download](https://github.com/FelipeMzero/SIASUS/raw/main/bdsia/BDSIA202611c.exe) |
| `BDSIA202610b.exe` | Outubro/2026 (rev. b) | 9.5 MB | Repositório | [⬇️ Download](https://github.com/FelipeMzero/SIASUS/raw/main/bdsia/BDSIA202610b.exe) |
| `BDSIA202609c.exe` | Setembro/2026 (rev. c) | 9.7 MB | Repositório | [⬇️ Download](https://github.com/FelipeMzero/SIASUS/raw/main/bdsia/BDSIA202609c.exe) |
| `BDSIA202608c.exe` | Agosto/2026 (rev. c) | 9.3 MB | Repositório | [⬇️ Download](https://github.com/FelipeMzero/SIASUS/raw/main/bdsia/BDSIA202608c.exe) |
| `BDNOTAS.TXT` | Documentação | 59.0 KB | Repositório | [⬇️ Download](https://github.com/FelipeMzero/SIASUS/raw/main/bdsia/BDNOTAS.TXT) |

## <a id="apac"></a>📦 APAC — Autorização de Procedimentos Ambulatoriais

> Sistema de captação de APAC magnética para procedimentos de alta complexidade.  
> **Fonte oficial:** `ftp://ftp.datasus.gov.br/siasus/APAC` | **Arquivos:** 0 | **Tamanho:** 0 B

_Nenhum arquivo sincronizado ainda. Execute o workflow `Sync DATASUS SIASUS`._

## <a id="fpo"></a>📦 FPO — Ficha de Programação Orçamentária

> Aplicativo para programação física e orçamentária dos estabelecimentos no SIA.  
> **Fonte oficial:** `ftp://ftp.datasus.gov.br/siasus/FPO` | **Arquivos:** 0 | **Tamanho:** 0 B

_Nenhum arquivo sincronizado ainda. Execute o workflow `Sync DATASUS SIASUS`._

## <a id="raas"></a>📦 RAAS — Registro das Ações Ambulatoriais de Saúde

> Sistema para registro de atenção domiciliar e atenção psicossocial (CAPS).  
> **Fonte oficial:** `ftp://ftp.datasus.gov.br/siasus/RAAS` | **Arquivos:** 0 | **Tamanho:** 0 B

_Nenhum arquivo sincronizado ainda. Execute o workflow `Sync DATASUS SIASUS`._

## <a id="autorizador"></a>📦 Autorizador — Autorizador SIA / APAC

> Módulo autorizador de procedimentos ambulatoriais e emissão de APAC.  
> **Fonte oficial:** `ftp://ftp.datasus.gov.br/siasus/autorizador` | **Arquivos:** 0 | **Tamanho:** 0 B

_Nenhum arquivo sincronizado ainda. Execute o workflow `Sync DATASUS SIASUS`._

## <a id="sisaih01"></a>📦 SISAIH01 — Captação de AIH (SIHSUS / sishaia)

> Sistema de captação e digitação de Autorização de Internação Hospitalar (AIH).  
> **Fonte oficial:** `ftp://ftp2.datasus.gov.br/public/sistemas/dsweb/SIHD/Programas` | **Arquivos:** 0 | **Tamanho:** 0 B

_Nenhum arquivo sincronizado ainda. Execute o workflow `Sync DATASUS SIASUS`._

## <a id="sihd2"></a>📦 SIHD2 — Sistema de Informação Hospitalar Descentralizado

> Processamento descentralizado das AIHs pelos gestores estaduais e municipais.  
> **Fonte oficial:** `ftp://ftp2.datasus.gov.br/public/sistemas/dsweb/SIHD/Programas` | **Arquivos:** 0 | **Tamanho:** 0 B

_Nenhum arquivo sincronizado ainda. Execute o workflow `Sync DATASUS SIASUS`._

## <a id="sihdts"></a>📦 SIHDTS — SIHD Terminal Server

> Versão Terminal Server do processamento hospitalar SIHD.  
> **Fonte oficial:** `ftp://ftp2.datasus.gov.br/public/sistemas/dsweb/SIHD/Programas` | **Arquivos:** 0 | **Tamanho:** 0 B

_Nenhum arquivo sincronizado ainda. Execute o workflow `Sync DATASUS SIASUS`._

## <a id="cnes"></a>📦 CNES / SCNES — Cadastro Nacional de Estabelecimentos de Saúde

> Instaladores, atualizações e tabelas de domínios do SCNES local.  
> **Fonte oficial:** `ftp://ftp.datasus.gov.br/cnes/Versoes-Fces-Nacional` | **Arquivos:** 0 | **Tamanho:** 0 B

_Nenhum arquivo sincronizado ainda. Execute o workflow `Sync DATASUS SIASUS`._

## <a id="ciha"></a>📦 CIHA — Comunicação de Informação Hospitalar e Ambulatorial

> Sistemas CIHA01 (captação) e CIHA02 (processamento) para atendimentos não-SUS.  
> **Fonte oficial:** `ftp://ftp.datasus.gov.br/CIHA/downloads` | **Arquivos:** 0 | **Tamanho:** 0 B

_Nenhum arquivo sincronizado ainda. Execute o workflow `Sync DATASUS SIASUS`._

## 🔄 Atualização Automática

Este repositório é sincronizado **diariamente às 6h (horário de Brasília)** via GitHub Actions:
- Arquivos menores que **95 MB** são versionados diretamente na branch `main`.
- Arquivos maiores ou iguais a **95 MB** (como o `SCNES*-COMPLETA.ZIP` e `SCNES*-ATUALIZACAO.ZIP`) são publicados automaticamente na Release `datasus-large` e indexados no catálogo.
- O catálogo JSON ([`docs/data/catalog.json`](docs/data/catalog.json)) e este `README.md` são regenerados a cada execução.

## 💻 Como Usar

### Pelo Portal Web (Recomendado)
Acesse [https://felipemzero.github.io/SIASUS/](https://felipemzero.github.io/SIASUS/) para buscar, filtrar por sistema, copiar o SHA-256 e baixar qualquer instalador com um clique.

### Clone do Repositório (raso)
```bash
git clone --depth 1 https://github.com/FelipeMzero/SIASUS.git
cd SIASUS
```

### Consulta Programática (JSON)
```bash
curl -s https://raw.githubusercontent.com/FelipeMzero/SIASUS/main/docs/data/catalog.json | jq .
```

## ⚖️ Licença e Dados Públicos

Os aplicativos e bases são de **domínio público**, mantidos pelo Ministério da Saúde / DATASUS.
Este repositório apenas espelha e organiza o acesso aos arquivos oficiais.

---

<div align="center">

**🤖 Atualizado automaticamente** | Última execução: 2026-12-30 20:30:33 BRT

📦 Total catalogado: 10 arquivos (65.7 MB)

</div>
