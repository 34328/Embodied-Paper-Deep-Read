import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'embodied-paper-deep-read' / 'scripts'))
from check_text_density import note_content, note_issues, prose_wall_runs, scan_with_layout


ROWS = [('项目', '信息'), ('标题', 'Example'), ('作者', 'A'), ('机构', '未注明'),
        ('发布', 'arXiv:2610.10528'), ('研读类别', '模型类')]
XML = '<h1>论文基本信息</h1><table>' + ''.join(
    f'<tr><td><p>{a}</p></td><td><p>{b}</p></td></tr>' for a, b in ROWS) + '</table>'
MD = '# 论文基本信息\n项目 | 信息\n--- | ---\n' + '\n'.join(f'{a} | {b}' for a, b in ROWS[1:])


class FullNote(unittest.TestCase):
    def test_real_table_not_heading_or_paragraph(self):
        self.assertFalse(note_issues(XML, 'html'))
        self.assertFalse(note_issues('# 研究笔记\n\n' + MD, 'markdown'))
        for draft in (XML.replace('</h1>', '</h1><p>摘要</p>'), XML.replace('机构', '作者'),
                      XML.replace('>未注明<', '><'), '<h1>研究背景</h1>' + XML):
            self.assertTrue(note_issues(draft, 'html'))
        for draft in ('# 论文基本信息\n摘要', MD.replace('发布 |', '机构 |'), '```\n' + MD + '\n```',
                      '# 正文\n已经开始介绍方法。\n' + MD):
            self.assertTrue(note_issues(draft, 'markdown'))

    def test_fetched_caption_and_visible_locators(self):
        content = XML + '<img caption="比较结果（PDF 第 2、8 页）"/><p>原文表 3</p>'
        fetched = json.dumps({'data': {'document': {'content': content}}})
        self.assertEqual(len(note_issues(*note_content(fetched, 'json'))), 2)
        self.assertTrue(note_issues(MD + '\n\n图注：原文公式（3）。', 'markdown'))

    def test_keep_technical_numbers_and_ignore_hidden_evidence(self):
        text = '图 1：第 2 层使用 K/V，版本为 v1.2，提高 3 个百分点。'
        self.assertFalse(note_issues(XML + '<p>' + text + '</p><!-- PDF 第 8 页 -->', 'html'))
        self.assertFalse(note_issues(MD + '\n\n' + text + '\n```\nPDF 第 8 页\n```', 'markdown'))

    def test_source_and_note_references(self):
        for text in ('详见附录 B.2。', '（Figure 3）', '论文图 1', '见原文表 3'):
            self.assertTrue(note_issues(XML + '<p>' + text + '</p>', 'html'), text)
        self.assertFalse(note_issues(MD + '\n\n图 1：网络架构。\n\n条件注入第 2 层（见图 1）。', 'markdown'))

    def test_structural_check_does_not_mask_prose_walls(self):
        _, items = scan_with_layout(XML + ('<p>' + '字' * 115 + '</p>') * 3, 'draft', 'html')
        self.assertEqual(len(prose_wall_runs(items)), 1)

    def test_feishu_heading_seq_and_hand_numbered_prefixes(self):
        valid = (
            XML
            + '<h1 seq="1" seq-level="auto">核心方法与技术细节</h1>'
            + '<h2 seq="1" seq-level="auto">强化学习后训练</h2>'
            + '<h3 seq="1" seq-level="auto">4 步采样调度</h3>'
            + '<h3 seq="auto" seq-level="auto">3D 空间特征</h3>'
        )
        self.assertFalse(note_issues(valid, 'html'))
        bad_headings = (
            '<h1 seq="1" seq-level="auto">1 研究背景与动机</h1>',
            '<h2 seq="1" seq-level="auto">2.1 模型架构</h2>',
            '<h2>2.4.3 历史记忆优势</h2>',
            '<h1 seq="1" seq-level="auto">一、研究背景</h1>',
            '<h2 seq="1">强化学习后训练</h2>',
        )
        for bad in bad_headings:
            with self.subTest(bad=bad):
                self.assertTrue(note_issues(XML + bad, 'html'))

    def test_formula_wall_in_single_subsection_is_flagged(self):
        eq_xml = '<p align="center"><latex>a_k = b_k + c_k</latex></p>'
        self.assertFalse(
            note_issues(XML + '<h3 seq="1" seq-level="auto">局部优化</h3>' + eq_xml * 3, 'html')
        )
        flagged_xml = note_issues(
            XML + '<h3 seq="1" seq-level="auto">局部优化</h3>' + eq_xml * 4, 'html'
        )
        self.assertTrue(any('formula density' in msg for msg in flagged_xml))
        split_xml = (
            XML
            + '<h3 seq="1" seq-level="auto">系数保持采样</h3>' + eq_xml * 2
            + '<h3 seq="auto" seq-level="auto">历史记忆优势</h3>' + eq_xml * 2
        )
        self.assertFalse(note_issues(split_xml, 'html'))

        eq_md = '\n\n$$a_k = b_k + c_k$$\n'
        self.assertFalse(note_issues(MD + '\n\n### 2.4.2 局部优化' + eq_md * 3, 'markdown'))
        flagged_md = note_issues(MD + '\n\n### 2.4.2 局部优化' + eq_md * 4, 'markdown')
        self.assertTrue(any('formula density' in msg for msg in flagged_md))


if __name__ == '__main__':
    unittest.main()
