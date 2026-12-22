#!/usr/bin/env python3
"""Build fixed service snapshots offline. --write is required to change outputs."""
from pathlib import Path
import argparse, hashlib, json
ROOT = Path(__file__).resolve().parents[1]
ALLOWED = {'host', 'host-suffix', 'host-keyword', 'host-wildcard', 'user-agent', 'ip-cidr', 'ip6-cidr', 'ip-asn'}

def file_header(group, metadata):
    return [
        '# Rules / Quantumult X / ' + Path(group['path']).name,
        '# 固定服务快照，按需手动复查；不自动跟随上游更新。',
        '# 来源：blackmatrix7/ios_rule_script；匹配类型、值与顺序保留，仅绑定现用策略。',
        '# Modifications (2026-12-16): grouped, policy bound, type lowercased, spacing normalized.',
        '# Source commit: ' + metadata['upstream_commit'],
        '# Attribution and license: ../licenses/blackmatrix7-GPL-2.0.txt',
        '# Modifications (2026-12-23): split TikTok/GitHub; retain generated compatibility entry.',
        '# 自动生成：python3 tools/build_services.py --write；不要直接编辑。',
    ]

def render(group, metadata):
    policies = {s['policy'] for s in metadata['sources'] if s['name'] in group['sources']}
    if len(policies) != 1:
        raise ValueError('Canonical service group must use one policy: ' + group['path'])
    policy = next(iter(policies))
    header = file_header(group, metadata) + [
        '# 单一策略 ' + policy + '；引用时可设 force-policy=' + policy + '；保留组间顺序。',
        '',
    ]
    count = 0
    for name in group['sources']:
        item = next(x for x in metadata['sources'] if x['name'] == name)
        raw = (ROOT / item['snapshot_path']).read_bytes()
        if hashlib.sha256(raw).hexdigest() != item['sha256']:
            raise ValueError('Source hash differs: ' + name)
        header += ['# === ' + name + ' -> ' + item['policy'] + ' ===', '# ' + item['url']]
        rules = []
        for line in raw.decode('utf-8-sig').splitlines():
            line = line.strip()
            if not line or line.startswith(('#', ';', '//')):
                continue
            fields = [value.strip() for value in line.split(',')]
            if len(fields) != 3 or fields[0].lower() not in ALLOWED:
                raise ValueError('Unsupported source syntax: ' + name)
            fields[0] = fields[0].lower()
            fields[2] = item['policy']
            rules.append(', '.join(fields))
        if len(rules) != item['rule_count']:
            raise ValueError('Source count differs: ' + name)
        header += rules + ['']
        count += len(rules)
    if count != group['rule_count']:
        raise ValueError('Group count differs')
    return '\n'.join(header)

def render_compatibility(group, metadata, canonical):
    """Derive active rows only from rendered canonical groups, never another source list."""
    lines = file_header(group, metadata) + [
        '# 仅供旧订阅兼容的合并入口；新配置分别引用 services-tiktok.list 和 services-github.list。',
        '# 混合策略文件，不添加统一 force-policy；不要与对应独立文件同时启用。',
        '',
    ]
    count = 0
    for path in group['includes']:
        lines += ['# === Compatibility include: ' + path + ' ===']
        rows = [line for line in canonical[path].splitlines()
                if line.strip() and not line.lstrip().startswith(('#', ';', '//'))]
        lines += rows + ['']
        count += len(rows)
    if count != group['rule_count']:
        raise ValueError('Compatibility count differs: ' + group['path'])
    return '\n'.join(lines)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='Explicitly regenerate committed lists')
    args = parser.parse_args()
    meta = json.loads((ROOT / 'metadata/service-snapshots.json').read_text())
    canonical = {g['path']: render(g, meta) for g in meta['groups']}
    compatibility = meta['compatibility_groups']
    outputs = dict(canonical)
    for group in compatibility:
        if group['path'] in outputs:
            raise ValueError('Duplicate output path: ' + group['path'])
        outputs[group['path']] = render_compatibility(group, meta, canonical)
    for group in meta['groups'] + compatibility:
        content = outputs[group['path']]
        target = ROOT / group['path']
        if args.write:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content)
        elif not target.is_file() or target.read_text() != content:
            raise SystemExit('Out of date: ' + group['path'])
        print(('Wrote ' if args.write else 'Verified ') + group['path'] + ' (' + str(group['rule_count']) + ' rules)')

if __name__ == '__main__':
    main()
