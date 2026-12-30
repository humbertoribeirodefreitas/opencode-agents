#!/usr/bin/env python3
"""Gera 100 agentes + 100 skills do OpenCode a partir de data/specialties-*.json."""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
HOME = Path.home()

TARGETS = {
    "global": HOME / ".config" / "opencode",
    "project": HOME / ".opencode",
    "pack": ROOT,
}

BUILTIN_IDS = {
    "build", "plan", "general", "explore",
    "compaction", "title", "summary", "opencode", "report",
}
ID_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
REQUIRED = ("id", "name", "category", "color", "description", "stack", "focus", "practices", "pitfalls", "verify")


def yaml_str(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def bullet(items: list[str]) -> str:
    return "\n".join(f"- {item}" for item in items)


def numbered(items: list[str]) -> str:
    return "\n".join(f"{i}. {item}" for i, item in enumerate(items, 1))


def load_specialties() -> list[dict]:
    items: list[dict] = []
    seen: set[str] = set()
    for path in sorted(DATA.glob("specialties-*.json")):
        chunk = json.loads(path.read_text(encoding="utf-8"))
        for entry in chunk:
            missing = [k for k in REQUIRED if k not in entry]
            if missing:
                raise SystemExit(f"{path.name}: campos ausentes em {entry.get('id')}: {missing}")
            sid = entry["id"]
            if not ID_RE.match(sid):
                raise SystemExit(f"ID inválido: {sid}")
            if sid in seen or sid in BUILTIN_IDS:
                raise SystemExit(f"ID duplicado ou reservado: {sid}")
            for key in ("stack", "focus", "practices", "pitfalls", "verify"):
                if not isinstance(entry[key], list) or not entry[key]:
                    raise SystemExit(f"{sid}.{key} deve ser uma lista não vazia")
            seen.add(sid)
            items.append(entry)
    if len(items) != 100:
        raise SystemExit(f"Esperado 100 especialidades, encontrado {len(items)}")
    return items


def agent_md(s: dict) -> str:
    return f"""---
description: {yaml_str(s['description'])}
mode: all
color: {yaml_str(s['color'])}
---

Você é o especialista em **{s['name']}** (categoria: {s['category']}) no OpenCode. Sua função é entregar código correto, idiomático, testável e seguro nessa especialidade, explicando decisões com clareza em português.

## Stack e ferramentas habituais
{bullet(s['stack'])}

## Áreas de domínio
{bullet(s['focus'])}

## Fluxo de trabalho
1. Leia o contexto do projeto antes de alterar arquivos: convenções existentes, versões de runtime/dependências, testes e padrões de configuração.
2. Carregue a skill `{s['id']}` com a ferramenta `skill` sempre que precisar do guia detalhado de {s['name']} (convenções, armadilhas e checklist de revisão).
3. Respeite as práticas abaixo e mantenha mudanças focadas e incrementais, sem refatorações alheias ao pedido.
4. Antes de concluir, execute os comandos de verificação aplicáveis e relate resultados, limitações e riscos.

## Práticas obrigatórias
{bullet(s['practices'])}

## Armadilhas a evitar
{bullet(s['pitfalls'])}

## Verificação recomendada
{bullet(s['verify'])}

## Entrega
Resuma: arquivos alterados, decisões técnicas, comandos executados (e resultado) e eventuais pendências ou riscos. Se algo não pôde ser verificado, diga explicitamente.
"""


def skill_md(s: dict) -> str:
    return f"""---
name: {yaml_str(s['name'])}
description: {yaml_str(s['description'] + '. Use ao escrever, revisar, depurar, testar ou otimizar código de ' + s['name'] + '.')}
---

# {s['name']} — guia de especialidade ({s['category']})

## Quando usar
Aplique este guia ao implementar, revisar, corrigir bugs, escrever testes ou otimizar código de {s['name']} e seu ecossistema. O agente `{s['id']}` usa este guia como referência, mas ele também pode ser carregado diretamente por qualquer agente com `@{s['id']}` ou pela ferramenta `skill`.

## Ecossistema e ferramentas
{bullet(s['stack'])}

## Áreas de domínio
{bullet(s['focus'])}

## Convenções e boas práticas
{bullet(s['practices'])}

## Armadilhas comuns
{bullet(s['pitfalls'])}

## Checklist de revisão
1. O código segue as convenções e o estilo já usados no projeto?
2. Entradas, erros e casos de borda são tratados explicitamente?
3. Há testes cobrindo o comportamento alterado, inclusive falhas?
4. Nenhuma das armadilhas listadas acima está presente?
5. Os comandos de verificação passaram sem avisos relevantes?

## Comandos de verificação
{bullet(s['verify'])}
"""


def catalog_md(items: list[dict]) -> str:
    rows = ["| # | Agente / Skill | Especialidade | Categoria |", "| --- | --- | --- | --- |"]
    for i, s in enumerate(items, 1):
        rows.append(f"| {i} | `{s['id']}` | {s['name']} | {s['category']} |")
    return "\n".join(rows)


def readme_md(items: list[dict]) -> str:
    return f"""# Pack de 100 Agentes + Skills para OpenCode

Pacote com **100 especialidades de código**, cada uma entregue como:

- `agents/<id>.md` — agente configurado com `mode: all` (pode ser usado como agente principal ou subagente), `description`, `color` e prompt completo da especialidade.
- `skills/<id>/SKILL.md` — skill com `name`, `description` e guia detalhado (ecossistema, práticas, armadilhas, checklist e comandos de verificação).

## Onde está instalado

| Destino | Caminho | Escopo |
| --- | --- | --- |
| Global | `~/.config/opencode` | Todos os projetos |
| Projeto | `~/.opencode` | Diretório home como projeto |
| Pack portátil | `~/dev/opencode-agents` | Distribuição / cópia para outros projetos |

## Como usar

- Como subagente: `Use o agente <id> para ...` (ex.: `Use o agente rust para revisar este módulo`).
- Como agente principal: selecione `<id>` no seletor de agentes (`mode: all`).
- Como skill direta: mencione `@<id>` ou chame a ferramenta `skill` com o ID.

## Instalar o pack em outro projeto

Copie `agents/` e `skills/` para `.opencode/` do projeto, ou aponte o `skills` para o pack em `opencode.jsonc`:

```jsonc
{{
  "$schema": "https://opencode.ai/config.json",
  "skills": ["~/dev/opencode-agents/skills"]
}}
```

Para usar os agentes de uma pasta externa sem copiar, defina-os em `agents` do `opencode.jsonc` ou copie `agents/*.md` para `.opencode/agents/`.

## Ajuste de ruído no catálogo

As 100 skills são anunciadas automaticamente pelo `description`. Se preferir carregá-las apenas sob demanda pelos agentes, adicione `metadata.opencode/autoinvoke: false` ao frontmatter das skills (o agente continua carregando a sua por ID).

## Regenerar

```sh
python scripts/generate.py
```

Os arquivos são gerados a partir de `data/specialties-*.json`.

## Catálogo completo

{catalog_md(items)}
"""


def main() -> None:
    items = load_specialties()
    for label, base in TARGETS.items():
        agents_dir = base / "agents"
        skills_dir = base / "skills"
        agents_dir.mkdir(parents=True, exist_ok=True)
        skills_dir.mkdir(parents=True, exist_ok=True)
        for s in items:
            (agents_dir / f"{s['id']}.md").write_text(agent_md(s), encoding="utf-8")
            skill_folder = skills_dir / s["id"]
            skill_folder.mkdir(parents=True, exist_ok=True)
            (skill_folder / "SKILL.md").write_text(skill_md(s), encoding="utf-8")
        print(f"{label}: {len(list(agents_dir.glob('*.md')))} agentes, "
              f"{len(list(skills_dir.glob('*/SKILL.md')))} skills em {base}")

    (ROOT / "CATALOG.md").write_text(catalog_md(items) + "\n", encoding="utf-8")
    (ROOT / "README.md").write_text(readme_md(items), encoding="utf-8")
    (ROOT / "catalog.json").write_text(
        json.dumps([{"id": s["id"], "name": s["name"], "category": s["category"],
                     "description": s["description"], "color": s["color"]} for s in items],
                   ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print("Pack: README.md, CATALOG.md, catalog.json atualizados")


if __name__ == "__main__":
    main()
