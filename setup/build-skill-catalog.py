#!/usr/bin/env python3
"""Build themed directories of links without duplicating skill entrypoints."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from html import escape
import json
import os
from pathlib import Path
import re
from urllib.parse import quote


CATEGORIES = {
    'development': ('Разработка', 'Реализация, отладка, архитектура, тесты и ревью.'),
    'design': ('Дизайн и UI', 'Интерфейсы, дизайн-системы, доступность и UI-анимация.'),
    'content': ('Контент и маркетинг', 'Тексты, соцсети, продвижение, аналитика контента и кампании.'),
    'media': ('Видео и звук', 'Монтаж, съёмка, композиции, звук и экспорт.'),
    'research': ('Исследования', 'Источники, информация, графы кода и анализ данных.'),
    'education': ('Образование', 'Поступление, экзамены, объяснение материала и обратная связь.'),
    'documents': ('Документы и схемы', 'Таблицы, PDF, слайды, документы, схемы и визуализация.'),
    'security': ('Безопасность', 'Защитный аудит, контроль доступа, секреты и безопасность поставки.'),
    'operations': ('Инфраструктура и рабочий процесс', 'Рантаймы, провайдеры, планирование, память и инструменты агента.'),
}

SOURCES = {
    'library-codex': 'GitHub · Codex',
    'library-dsh': 'GitHub · DSH',
    'local-codex': 'Локально · Codex',
    'local-claude': 'Локально · Claude',
    'local-shared': 'Локально · Agents',
    'cache-codex': 'Кэш · Codex',
    'cache-claude': 'Кэш · Claude',
}

EXCLUDED = {'.git', '.trash', 'node_modules', 'vendor', '__pycache__'}
NAME = re.compile(r'^name\s*:\s*["\']?([A-Za-z0-9_.:-]+)', re.MULTILINE)


@dataclass(frozen=True)
class Entry:
    path: Path
    relative: Path
    name: str
    source: str
    package: str
    version: str
    category: str
    task: str
    policy: str

    @property
    def identity(self) -> str:
        return f'{self.package}:{self.name}' if self.package else self.name


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding='utf-8'))


def read_entrypoints(root: Path, include_root_symlinks: bool):
    if not root.is_dir():
        return
    paths = set(root.rglob('SKILL.md'))
    if include_root_symlinks:
        paths.update(p / 'SKILL.md' for p in root.iterdir() if p.is_symlink())
    for path in sorted(paths):
        if not EXCLUDED.intersection(path.relative_to(root).parts) and path.is_file():
            yield path


def frontmatter(path: Path) -> tuple[str, str]:
    text = path.read_text(encoding='utf-8-sig')
    lines = text.splitlines()
    if lines and lines[0] == '---' and '---' in lines[1:]:
        return '\n'.join(lines[1:lines.index('---', 1)]), text
    return '', text


def read_policy(path: Path, header: str, text: str) -> str:
    agent = path.parent / 'agents' / 'openai.yaml'
    if re.search(r'^disable-model-invocation\s*:\s*true\b', header, re.MULTILINE | re.IGNORECASE):
        return 'ручной'
    if agent.is_file() and re.search(r'^\s*allow_implicit_invocation\s*:\s*false\b', agent.read_text(encoding='utf-8-sig'), re.MULTILINE | re.IGNORECASE):
        return 'ручной'
    if re.search(r'(?:explicit invocation only|explicit-only|только по явному вызову)', text[:4000], re.IGNORECASE):
        return 'см. ограничения'
    return 'по задаче'


def collect(repo: Path, home: Path | None, regular: dict, plugins: dict) -> list[Entry]:
    roots = {'library-codex': repo / 'codex' / 'skills', 'library-dsh': repo / 'skills'}
    if home:
        roots.update({
            'local-codex': home / '.codex' / 'skills',
            'local-claude': home / '.claude' / 'skills',
            'local-shared': home / '.agents' / 'skills',
            'cache-codex': home / '.codex' / 'plugins' / 'cache',
            'cache-claude': home / '.claude' / 'plugins' / 'cache',
        })
    missing = set()
    entries = []
    for source, root in roots.items():
        for path in read_entrypoints(root, source.startswith('local-')):
            relative = path.relative_to(root)
            package = version = ''
            is_cache = source.startswith('cache-')
            if is_cache:
                if len(relative.parts) < 4:
                    raise ValueError(f'Unexpected cache layout: {source}/{relative}')
                _, package, version = relative.parts[:3]
            head, text = frontmatter(path)
            match = NAME.search(head)
            fallback = package if is_cache and len(relative.parts) == 4 else path.parent.name
            name = (match[1] if match else fallback).lower()
            mapping = plugins.get(source.removeprefix('cache-'), {}).get(package, {}) if is_cache else regular
            if name not in mapping:
                missing.add('/'.join(x for x in [source, package, name] if x))
                continue
            category, task = mapping[name]
            if category not in CATEGORIES or not isinstance(task, str) or not task.strip():
                raise ValueError(f'Invalid classification: {name}, {category}, {task}')
            entries.append(Entry(path, relative, name, source, package, version, category, task, read_policy(path, head, text)))
    if missing:
        raise ValueError('Unclassified entrypoints:\n  ' + '\n  '.join(sorted(missing)))
    return sorted(entries, key=lambda e: (e.category, e.name, e.source, str(e.relative)))


def md(text: str) -> str:
    return text.replace('|', '\\|').strip()


def relative_link(source: Path, target: Path) -> str:
    return quote(os.path.relpath(target, source), safe='/-._~')


def index(entries: list[Entry], output: Path, local: bool) -> dict[Path, str]:
    counts = Counter(e.source for e in entries)
    namespaces = {e.identity for e in entries}
    intro = [
        '# Каталог скиллов',
        '',
        f'**{len(entries)} входов** в {len(namespaces)} группах по имени и пространству имён.',
        '',
        'Папки содержат указатели на исходные инструкции. Один вход учитывается в одной основной теме. '
        'Разные установки, версии и копии показаны отдельно. Папки не влияют на обнаружение скиллов ассистентом.',
        '',
        'Начни с темы и уточни тип работы. Выбери один основной workflow. '
        'Добавь отдельную проверку, когда это часть задачи. Уважай ограничения ручного вызова и доступность инструментов.',
        '',
    ]
    if local:
        intro.extend([
            '[Поиск по всему каталогу](index.html) · [Данные каталога](inventory.json)',
            '',
            'Раздел «Кэш» показывает файлы плагинов на диске. Доступность, подключение и авторизация проверяются в текущем сеансе. '
            'Локальные пути и записи плагинов предназначены для этого компьютера.',
            '',
        ])
    else:
        intro.extend([
            '[Правила выбора и примеры](../codex/skills/skill-router/references/collection-routing.md)',
            '',
            'DSH — отдельная исходная коллекция. Используй адаптированный вход Codex, если задача выполняется в Codex. '
            'Состав продуктовой библиотеки и установщик описаны в [README](../README.md).',
            '',
        ])
    intro.extend(['| Папка | Что в ней | Входов |', '|---|---|---:|'])
    folders = {}
    for key, (title, summary) in CATEGORIES.items():
        folder = output / key
        path = folder / 'README.md'
        batch = [e for e in entries if e.category == key]
        intro.append(f'| [{title}]({key}/README.md) | {summary} | {len(batch)} |')
        grouped = {}
        for entry in batch:
            grouped.setdefault(entry.identity, []).append(entry)
        body = [f'# {title}', '', summary, '', '[Все темы](../README.md)']
        sections = {}
        for identity, items in grouped.items():
            sections.setdefault(items[0].task, []).append((identity, items))
        for task, section in sorted(sections.items()):
            body.extend(['', f'## {md(task)}', '', '| Скилл | Где находится и как вызывается |', '|---|---|'])
            for identity, items in section:
                links = []
                for e in items:
                    label = SOURCES[e.source] + (f' {e.version}' if e.version else '')
                    subpath = e.relative.parent
                    nested = not e.package and len(subpath.parts) > 1
                    suffix = f' · {md(str(subpath.parent))}' if nested else ''
                    links.append(f'[{label}{suffix}]({relative_link(folder, e.path)}) ({e.policy})')
                body.append(f'| `{identity}` | {"<br>".join(links)} |')
        folders[path] = '\n'.join(body) + '\n'
    intro.extend(['', '| Источник | Входов |', '|---|---:|'])
    for source, label in SOURCES.items():
        if source in counts:
            intro.append(f'| {label} | {counts[source]} |')
    folders[output / 'README.md'] = '\n'.join(intro) + '\n'
    return folders


def search_page(entries: list[Entry], root: Path) -> str:
    page = ['''<!doctype html><html lang="ru"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Каталог скиллов</title>
<style>
body{font:1rem/1.6 system-ui,sans-serif;margin:0 auto;max-width:1100px;padding:1rem;color:#182131;background:#f5f7fa}
h1{margin-bottom:0} a{color:#164683} label{display:block;font-weight:650}
input,select{font:inherit;border:1px solid #65728b;border-radius:.35rem;padding:.55rem;background:white;color:#182131}
input{width:min(100%,30rem);box-sizing:border-box} nav{display:flex;gap:.5rem;flex-wrap:wrap;margin:1rem 0}
ul{list-style:none;padding:0} li{border:1px solid #ccd3df;background:white;border-radius:.5rem;padding:.6rem .8rem;margin:.45rem 0}
small{color:#43536d;overflow-wrap:anywhere}
</style><main><h1>Каталог скиллов</h1><p>Поиск по именам, назначению и источникам.</p>
<label for="search">Что нужно сделать</label><input id="search" type="search">
<nav aria-label="Фильтры"><div><label for="topic">Тема</label><select id="topic"><option value="">Все темы</option>''']
    for key, (label, _) in CATEGORIES.items():
        page.append(f'<option value="{key}">{escape(label)}</option>')
    page.append('</select></div><div><label for="source">Источник</label><select id="source"><option value="">Все источники</option>')
    for key, label in SOURCES.items():
        page.append(f'<option value="{key}">{escape(label)}</option>')
    page.append('</select></div></nav><p id="count" aria-live="polite"></p><ul id="catalog">')
    for e in entries:
        target = relative_link(root, e.path)
        source_label = SOURCES[e.source] + (f' {e.version}' if e.version else '')
        page.append(
            f'<li data-topic="{e.category}" data-source="{e.source}"><a href="{target}">{escape(e.identity)}</a> '
            f'— {escape(e.task)}<br><small>{escape(CATEGORIES[e.category][0])} · '
            f'{escape(source_label)} · {escape(e.policy)} · {escape(str(e.relative.parent))}</small></li>'
        )
    page.append(r'''</ul></main><script>
const search = document.getElementById('search');
const topic = document.getElementById('topic');
const source = document.getElementById('source');
const rows = [...document.querySelectorAll('#catalog li')];
const count = document.getElementById('count');
function filter() {
  const terms = search.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
  let matches = 0;
  for (const row of rows) {
    const text = row.textContent.toLowerCase();
    const visible = (!topic.value || row.dataset.topic === topic.value) &&
      (!source.value || row.dataset.source === source.value) &&
      terms.every(term => text.includes(term));
    row.hidden = !visible;
    if (visible) matches++;
  }
  count.textContent = `Найдено: ${matches} из ${rows.length}`;
}
search.addEventListener('input', filter);
topic.addEventListener('change', filter);
source.addEventListener('change', filter);
filter();
</script></html>''')
    return '\n'.join(page) + '\n'


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--categories', type=Path)
    parser.add_argument('--plugins', type=Path)
    parser.add_argument('--local-home', type=Path)
    parser.add_argument('--output', type=Path)
    parser.add_argument('--check', action='store_true', help='Compare the generated catalog to the files on disk.')
    args = parser.parse_args()
    if args.local_home and (not args.output or not args.categories or not args.plugins):
        parser.error('Local catalogs require --output, --categories and --plugins.')
    repo = args.repo.resolve()
    root = (args.output or repo / 'catalog').resolve()
    if args.local_home and root.is_relative_to(repo):
        parser.error('Put the machine-local catalog outside the repository.')
    regular = read_json(args.categories or repo / 'setup' / 'skill-categories.json')
    plugins = read_json(args.plugins) if args.local_home else {}
    entries = collect(repo, args.local_home, regular, plugins)
    files = index(entries, root, bool(args.local_home))
    if args.local_home:
        files[root / 'index.html'] = search_page(entries, root)
        files[root / 'inventory.json'] = json.dumps([
            {'name': e.name, 'identity': e.identity, 'source': e.source, 'location': relative_link(root, e.path),
             'topic': e.category, 'task': e.task, 'policy': e.policy, 'version': e.version}
            for e in entries
        ], ensure_ascii=False, indent=2) + '\n'
    changed = []
    for path, content in files.items():
        if path.exists() and path.read_text(encoding='utf-8') == content:
            continue
        changed.append(path.relative_to(root).as_posix())
        if not args.check:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding='utf-8')
    if args.check and changed:
        raise SystemExit('Catalog is out of date: ' + ', '.join(changed))
    print(json.dumps({'entries': len(entries), 'sources': Counter(e.source for e in entries), 'changed': changed}, ensure_ascii=False))


if __name__ == '__main__':
    main()
