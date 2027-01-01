#!/usr/bin/env python3
"""检查三段式教案。默认只检查试点目录，也可指定文件或目录。"""
import argparse
import json
from functools import lru_cache
from pathlib import Path
import re

from check_knowledge import POINT, links_in, resolve_link

ROOT = Path(__file__).resolve().parents[1]
PILOT = ROOT / 'learning/1-notes/00-environment/0.1-what-is-web-app'
SECTIONS = ['## 一、本节需要掌握的知识点', '## 二、核心知识总结', '## 三、详细讲解与案例']
ITEM = re.compile(r'([1-9]\d*)\. \*\*([^*]+)\*\*：(.+)')
QUIZ = '### 本节自测'
CRITERION = re.compile(r'- \[[ xX]\] \*\*([^*]+)\*\*：(.+)')


def prose(text, errors):
    """跳过代码块，避免把示例中的标题或列表当作教案结构。"""
    fence = ''
    for raw in text.splitlines():
        line = raw.strip()
        if fence:
            if line.startswith(fence) and not line.strip(fence[0]):
                fence = ''
        elif match := re.match(r'(`{3,}|~{3,})', line):
            fence = match[1]
        elif line and line != '---' and not re.fullmatch(r'<a id="[^"]+"></a>', line):
            yield line
    if fence:
        errors.append('代码块没有结束')


def wording_hints(section, name, sentence, goal=None):
    """提示值得复核的写法。词语本身不能决定技术结论是否正确。"""
    if re.search(r'谁|各管什么|怎么回事|看一看|看看|[？?]$', sentence):
        yield 'Q01 请明确技术对象和职责，把口语提问留给详解或自测'
    if re.search(r'一定会|总是|绝对|永远|必然|任何情况下', sentence):
        yield 'Q02 请核对绝对表述的成立条件和例外'
    if re.search(r'例如|比如|以.+为例|用一个.+说明', sentence):
        yield 'Q03 请检查是否用单个案例代替了一般规律'
    if re.search(r'上述|如前所述|前面提到|^(它们?|这个|这些|这样)', sentence):
        yield 'Q04 请明确指代对象，确保单独阅读也能理解'
    if section == '总结' and (sentence == goal or re.match(r'^(了解|理解|掌握|学会|熟悉)', sentence)):
        yield 'Q05 请直接给出结论，避免重复学习目标'
    if re.fullmatch(r'(初步|深入|充分)?(了解|理解|掌握|学会|熟悉)' + re.escape(name)
                    + r'(的相关知识|的基本概念)?[。.]?', sentence) or '相关知识点' in sentence:
        yield 'Q06 请说明具体能力或关系，避免只重复知识点名称'


def check(text, hints=None, review=None):
    errors = []
    lines = list(prose(text, errors))
    if not lines or not lines[0].startswith('# ') or sum(x.startswith('# ') for x in lines) != 1:
        errors.append('首行应为唯一的一级标题')
    elif review is not None:
        review['标题'] = lines[0][2:].strip()
    if [x for x in lines if x.startswith('## ')] != SECTIONS:
        return errors + ['请按顺序保留三个二级标题：' + '、'.join(SECTIONS)]
    first, second, third = map(lines.index, SECTIONS)
    if any(x != '>' and not x.startswith('> ') for x in lines[1:first]):
        errors.append('标题和第一部分之间只放引用格式的导航与前置知识')

    if not any(re.fullmatch(r'> 前置知识：.+', x) for x in lines[1:first]):
        errors.append('请写明前置知识，没有则写「> 前置知识：无」')
    if review is not None:
        review['前置'] = [x[2:] for x in lines[1:first] if x.startswith('> 前置知识：')]
        review['附加小节'] = [x.lstrip('# ') for x in lines[third+1:]
                           if re.match(r'^#{3,6} ', x) and not x.startswith('### 3.') and x != QUIZ]
    level = 2
    for line in lines[third+1:]:
        if heading := re.match(r'^(#+) ', line):
            depth = len(heading[1])
            if depth > level + 1 or depth > 6:
                errors.append(f'标题层级有误：{line}')
            level = depth

    objectives = {}

    def items(rows, section):
        names = []
        entries = {}
        for number, row in enumerate(rows, 1):
            m = ITEM.fullmatch(row)
            if not m or not m[2].strip() or not m[3].strip():
                errors.append(f'{section}第 {number} 条应写成「{number}. **名称**：内容」')
                continue
            if m[1] != str(number):
                errors.append(f'{section}编号应为 {number}')
            name, sentence = m[2].strip(), m[3].strip()
            names.append(name)
            if hints is not None and sentence in entries.values():
                hints.append(f'{section}第 {number} 条「{name}」Q08 与其他条目内容相同，请区分能力')
            entries[name] = sentence
            if section == '目标':
                objectives[name] = sentence
            if hints is not None and section in ('目标', '总结'):
                for hint in wording_hints(section, name, sentence, objectives.get(name)):
                    hints.append(f'{section}第 {number} 条「{name}」{hint}')
            if section == '总结':
                count = len(re.findall(r'[\u3400-\u9fff\U00020000-\U0002fa1f]', m[3]))
                if count > 40:
                    errors.append(f'「{m[2]}」总结有 {count} 个汉字，最多 40 个')
            if section == '自测' and not m[3].endswith(('？', '?')):
                errors.append(f'「{m[2]}」自测请写成问题')
        if review is not None:
            review[section] = entries
        return names

    goals = items(lines[first+1:second], '目标')
    if not 1 <= len(goals) <= 4 or len(set(goals)) != len(goals):
        errors.append('需要 1–4 个名称不同的知识点')
    if items(lines[second+1:third], '总结') != goals:
        errors.append('总结的名称和顺序应与目标一致')

    headings = [i for i in range(third+1, len(lines)) if lines[i].startswith('### ')]
    titles = [lines[i] for i in headings]
    expected = [f'### 3.{n} {name}' for n, name in enumerate(goals, 1)]
    if titles[:len(goals)] != expected or any(re.match(r'### \d', h) for h in titles[len(goals):]):
        errors.append('详解应依次使用 ' + '、'.join(expected))
    if titles.count(QUIZ) != 1:
        errors.append('需要一个「### 本节自测」')
    for n, (start, end) in enumerate(zip(headings, headings[1:] + [len(lines)])):
        body = lines[start+1:end]
        if review is not None and n < len(goals):
            review.setdefault('详解', {})[goals[n]] = next((x for x in body if not x.startswith('#')), '')
        if n < len(goals) and not any(not x.startswith('#') for x in body):
            errors.append(f'「{goals[n]}」缺少文字讲解')
        if lines[start] == QUIZ and items(body, '自测') != goals:
            errors.append('自测应按顺序覆盖每个知识点')
    return errors


@lru_cache(maxsize=None)
def mappings(manifest):
    data = json.loads(manifest.read_text(encoding='utf-8'))
    return {point['theory']: point for point in data['points']}


def check_links(file, text, root, review=None):
    """按阶段清单核对配套资料。文件和锚点是否存在由知识地图检查器验证。"""
    if not file.is_relative_to(root / 'learning/1-notes'):
        return []
    stage = file.name.split('.')[0]
    manifest = root / 'docs/stages' / f'stage-{stage}.json'
    if not manifest.is_file():
        return ['找不到阶段清单']
    point = mappings(manifest).get(file.relative_to(root).as_posix())
    if not point:
        return ['教案未列入阶段清单']
    targets = {resolve_link(file, link.target, root) for link in links_in(text)}
    errors = []
    for key in ('example', 'exercise', 'practice'):
        if resolve_link(root / 'index.md', point[key], root) not in targets:
            errors.append(f'缺少配套链接 {point[key]}')
    if review is not None:
        errors.extend(check_scope(file, root, point, review))
    return errors


def plain_title(title):
    """忽略地图中的加粗、行内代码标记和斜线旁的排版空格。"""
    return re.sub(r'\s*/\s*', '/', title.replace('**', '').replace('`', '').strip())


@lru_cache(maxsize=None)
def map_titles(root):
    result = {}
    for source in sorted((root / 'knowledge-map').glob('[0-9][0-9]-*.md')):
        text = source.read_text(encoding='utf-8')
        rows = text.splitlines()
        for link in links_in(text):
            if not link.checkbox:
                continue
            target = resolve_link(source, link.target, root)
            label = re.match(r'^\s*-\s+\[[ xX]\]\s+\[(.+?)\]\(', rows[link.line-1])
            if target and label:
                result.setdefault(target[0], []).append(plain_title(label[1]))
    return result


def check_exercise(text, review):
    errors = []
    lines = list(prose(text, errors))
    if [x for x in lines if x.startswith('# ')] != ['# ' + review['标题'] + '：独立练习']:
        errors.append('Q07 练习标题应为教案标题加「：独立练习」')
    if lines.count('## 验收标准') != 1:
        return errors + ['Q10 练习应有唯一的「## 验收标准」']
    criteria = {}
    names = []
    for line in lines[lines.index('## 验收标准')+1:]:
        if line.startswith('## '):
            break
        item = CRITERION.fullmatch(line)
        if not item or not item[1].strip() or not item[2].strip():
            errors.append('Q10 验收项应写成「- [ ] **名称**：可观察的结果」')
            continue
        name = item[1].strip()
        names.append(name)
        criteria.setdefault(name, []).append(item[2].strip())
    review['验收'] = criteria
    goals = list(review['目标'])
    # 项目要求每篇至少两项验收。只有一个目标时，用两种证据验证同一能力。
    if names != (goals * 2 if len(goals) == 1 else goals):
        errors.append('Q10 验收项名称和顺序须对应目标，单目标需两项同名验收')
    if len({x for group in criteria.values() for x in group}) < len(names):
        errors.append('Q11 验收内容重复，请分别写出可核对的证据')
    return errors


def check_scope(file, root, point, review):
    number = POINT.match(file.name)
    if not number or not review['标题'].startswith(number[1] + ' '):
        return ['Q07 文件名编号与教案标题编号不一致']
    errors = []
    titles = map_titles(root).get(file, [])
    if point.get('id') != number[1] or titles != [plain_title(review['标题'])]:
        errors.append(f'Q07 核对阶段编号、地图链接及标题，地图中找到 {titles}')
    review['地图'] = titles
    review['配套'] = [point[key] for key in ('example', 'exercise', 'practice')]
    exercise = resolve_link(root / 'index.md', point['exercise'], root)
    if not exercise or not exercise[0].is_relative_to(root / 'learning/3-exercises') or not exercise[0].is_file():
        return errors + ['Q10 未找到配套独立练习']
    return errors + check_exercise(exercise[0].read_text(encoding='utf-8'), review)


def show_review(file, review):
    print(f"\n{file}  {review['标题']}")
    print(*review['前置'])
    if review['附加小节']:
        print('核对辅助和选读范围', '、'.join(review['附加小节']))
    if '地图' in review:
        print('地图', *review['地图'])
        print('配套', *review['配套'])
    for n, (name, goal) in enumerate(review['目标'].items(), 1):
        print(f'  3.{n} {name}  目标 {goal}')
        for section in ('总结', '详解', '自测'):
            print('   ', section if section != '详解' else '详解开头', review[section][name])
        for criterion in review.get('验收', {}).get(name, []):
            print('    验收', criterion)


def main(paths, review=False):
    map_titles.cache_clear()
    mappings.cache_clear()
    files = set()
    for path in paths:
        candidates = path.rglob('*.md') if path.is_dir() else [path]
        found = {p for p in candidates if p.is_file() and p.suffix == '.md' and p.name != 'README.md'}
        if not found:
            print(f'{path}：未找到教案')
            return 2
        files.update(found)
    failed = 0
    hint_count = 0
    for file in sorted(files):
        text = file.read_text(encoding='utf-8')
        hints = []
        record = {}
        errors = check(text, hints, record)
        if not errors:
            errors.extend(check_links(file.resolve(), text, ROOT, record))
            if review:
                show_review(file, record)
        hint_count += len(hints)
        for hint in hints:
            print(f'{file}：表达提示 {hint}')
        if errors:
            failed += 1
            print(f'{file}：' + '；'.join(errors))
    print(f'教案格式检查：共 {len(files)} 篇，通过 {len(files)-failed} 篇，失败 {failed} 篇')
    print(f'表达提示 {hint_count} 条。技术准确性和内容覆盖仍需逐点复核。')
    if review:
        print('请通读正文和任务后复核。Q07 标题承诺有无遗漏或越界？Q08 每点能否单独验证？'
              'Q09 哪些内容可后置？Q10 换个案例还能测到同一能力吗？Q11 哪个反例能推翻结论？')
    return int(bool(failed))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('paths', nargs='*', type=Path, default=[PILOT])
    parser.add_argument('--review', action='store_true', help='并排展示每点的目标、总结、详解开头、自测和练习验收依据')
    args = parser.parse_args()
    raise SystemExit(main(args.paths, args.review))
