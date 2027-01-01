from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1]))
from check_note_template import check, check_exercise, check_links, main

NOTE = """# 0.1.1 测试
> 目录
>
> 前置知识：无
## 一、本节需要掌握的知识点
1. **请求**：找出请求方法。
## 二、核心知识总结
1. **请求**：方法表示操作。
## 三、详细讲解与案例
### 3.1 请求
查看请求方法。
```md
## 不是标题
```
### 本节自测
1. **请求**：方法是什么？
"""


class TemplateTests(unittest.TestCase):
    def test_wording_hints(self):
        for code, original, replacement in [
            ('Q01', '找出请求方法。', '分清谁显示列表，谁检查访问权限。'),
            ('Q02', '方法表示操作。', '请求一定会成功。'),
            ('Q03', '找出请求方法。', '用一个按钮说明网页技术的分工。'),
            ('Q04', '方法表示操作。', '它决定操作。'),
            ('Q05', '方法表示操作。', '找出请求方法。'),
            ('Q06', '找出请求方法。', '了解请求的相关知识。'),
        ]:
            with self.subTest(code=code):
                hints = []
                self.assertEqual(check(NOTE.replace(original, replacement), hints), [])
                self.assertIn(code, ' '.join(hints))

    def test_questions_and_examples_in_details_are_allowed(self):
        hints = []
        text = NOTE.replace('方法是什么？', '谁发送请求？').replace(
            '查看请求方法。', '例如，查看请求方法。\n```text\n1. **请求**：谁发送请求？\n```')
        self.assertEqual(check(text, hints), [])
        self.assertEqual(hints, [])

    def test_cli_distinguishes_hints_and_errors(self):
        with tempfile.TemporaryDirectory() as folder, redirect_stdout(StringIO()) as output:
            file = Path(folder) / 'lesson.md'
            file.write_text(NOTE.replace('找出请求方法。', '谁发起请求？'))
            self.assertEqual(main([file]), 0)
            self.assertIn('lesson.md：表达提示 目标第 1 条「请求」Q01', output.getvalue())
            file.write_text(file.read_text().replace('方法表示操作', '字'*41))
            self.assertEqual(main([file]), 1)

    def test_limit(self):
        self.assertEqual(check(NOTE.replace('方法表示操作', 'HTTP ' + '字'*40)), [])
        self.assertIn('41', str(check(NOTE.replace('方法表示操作', '字'*41))))

    def test_structure(self):
        for old, new in [
            ('## 二', '## 三'), ('> 前置知识：无', '> 前置知识：'),
            ('### 3.1', '##### 跳级\n### 3.1'), ('1. **请求**：方法', '2. **响应**：方法'),
            ('3.1 请求', '3.2 请求'), ('查看请求方法。', ''), ('本节自测', '练习'),
            ('请求**：方法是什么？', '响应**：方法是什么？'), ('？', '。'),
            ('1. **请求**：找出请求方法。', ''), ('# 0.1.1 测试', ''),
        ]:
            with self.subTest(old=old):
                self.assertTrue(check(NOTE.replace(old, new)))

    def test_point_count_and_order(self):
        def expand(names):
            result = NOTE
            for block in ('1. **请求**：找出请求方法。', '1. **请求**：方法表示操作。',
                          '### 3.1 请求\n查看请求方法。', '1. **请求**：方法是什么？'):
                copies = [block.replace('1', str(n), 1).replace('请求', name)
                          for n, name in enumerate(names, 1)]
                result = result.replace(block, '\n'.join(copies))
            return result

        for names in ('甲', '甲乙', '甲乙丙', '甲乙丙丁'):
            self.assertEqual(check(expand(names)), [])
        self.assertTrue(check(expand('甲乙丙丁戊')))
        self.assertTrue(check(expand('甲甲')))
        self.assertTrue(check(expand('甲乙').replace('1. **甲**：方法表示', '1. **乙**：方法表示')))

    def test_links_match_manifest(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            manifest = root / 'docs/stages/stage-0.json'
            manifest.parent.mkdir(parents=True)
            note = 'learning/1-notes/0.1.1.test.md'
            point = dict(theory=note, example='a.html', exercise='b.md', practice='c.md#p')
            manifest.write_text(json.dumps(dict(points=[point])))
            links = '[示例](../../a.html) [练习](../../b.md) [实践](../../c.md#p)'
            self.assertEqual(check_links(root/note, links, root), [])
            self.assertEqual(len(check_links(root/note, links.replace('#p', '#q'), root)), 1)
            self.assertEqual(len(check_links(root/note, '', root)), 3)

    def test_old_anchor_and_repeated_objective(self):
        note = NOTE.replace('> 目录', '<a id="原题"></a>\n> 目录')
        self.assertEqual(check(note), [])
        repeated = note.replace('找出请求方法。', '找出请求方法。\n2. **请求方法**：找出请求方法。')
        hints = []
        check(repeated, hints)
        self.assertIn('Q08', ' '.join(hints))

    def test_criteria_follow_objectives(self):
        exercise = """# 0.1.1 测试：独立练习
## 验收标准
- [x] **请求**：记录请求方法。
- [ ] **响应**：记录响应状态。
## 排错任务
- [ ] 另外的检查项。
"""
        review = {'标题': '0.1.1 测试', '目标': ['请求', '响应']}
        self.assertEqual(check_exercise(exercise, review), [])
        for old, new, code in [
            ('测试', '其他标题', 'Q07'), ('## 验收标准', '## 验收标准\n## 验收标准', 'Q10'),
            ('**响应**', '**请求**', 'Q10'), ('记录请求方法。', ' ', 'Q10'),
            ('记录响应状态。', '记录请求方法。', 'Q11'),
            ('- [ ] **响应**：记录响应状态。', '', 'Q10'),
        ]:
            with self.subTest(old=old):
                self.assertIn(code, str(check_exercise(exercise.replace(old, new), review)))
        review['目标'].reverse()
        self.assertIn('Q10', str(check_exercise(exercise, review)))

    def test_project_titles_and_semantic_review(self):
        with tempfile.TemporaryDirectory() as folder, redirect_stdout(StringIO()) as out:
            root = Path(folder).resolve()
            note = root / 'learning/1-notes/0.1.1.test.md'
            exercise = root / 'learning/3-exercises/0.1.1.test.md'
            manifest = root / 'docs/stages/stage-0.json'
            index = root / 'knowledge-map/01-test.md'
            for path in (note, exercise, manifest, index):
                path.parent.mkdir(parents=True)
            note.write_text(NOTE + '### 配套\n[示例](../../a.html) [练习](../3-exercises/0.1.1.test.md) [实践](../../c.md#p)\n')
            point = dict(id='0.1.1', theory=note.relative_to(root).as_posix(), example='a.html',
                         exercise=exercise.relative_to(root).as_posix(), practice='c.md#p')
            manifest.write_text(json.dumps(dict(points=[point])))
            entry = '- [x] [0.1.1 **测试**](../learning/1-notes/0.1.1.test.md)'
            index.write_text(entry)
            exercise.write_text("""# 0.1.1 测试：独立练习
## 验收标准
- [ ] **请求**：写出读取请求的方法。
- [ ] **请求**：修改按钮颜色。
""")
            with patch('check_note_template.ROOT', root):
                # 同名但偏题的内容要交给复核者判断，报告不能隐藏原文。
                self.assertEqual(main([note], review=True), 0)
                for expected in ('修改按钮颜色', '方法表示操作', '查看请求方法', '方法是什么', 'Q09'):
                    self.assertIn(expected, out.getvalue())
                for wrong in (entry.replace('测试', '其他标题'), entry.replace('0.1.1.test', '0.1.2.test')):
                    index.write_text(wrong)
                    self.assertEqual(main([note]), 1)
                index.write_text(entry)
                note.write_text(note.read_text().replace('# 0.1.1', '# 0.1.2'))
                self.assertEqual(main([note]), 1)
                self.assertIn('Q07 文件名编号', out.getvalue())
                note.write_text(note.read_text().replace('# 0.1.2', '# 0.1.1'))
                exercise.unlink()
                self.assertEqual(main([note]), 1)
                self.assertIn('Q10 未找到配套独立练习', out.getvalue())

    def test_directory(self):
        with tempfile.TemporaryDirectory() as folder, redirect_stdout(StringIO()):
            root = Path(folder)
            (root / 'README.md').write_text('导航')
            self.assertEqual(main([root]), 2)
            (root / 'chapter').mkdir()
            file = root / 'chapter/lesson.md'
            file.write_text(NOTE)
            self.assertEqual(main([root]), 0)
            file.write_text('缺少正文')
            self.assertEqual(main([file]), 1)
