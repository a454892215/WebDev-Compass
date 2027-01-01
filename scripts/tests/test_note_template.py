from contextlib import redirect_stdout
from io import StringIO
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1]))
from check_note_template import check, check_links, main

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
