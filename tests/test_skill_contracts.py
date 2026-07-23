from pathlib import Path
import unittest


ROOT = Path(__file__).parents[1]


class SkillContractTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        cls.readme = (ROOT / "README.md").read_text(encoding="utf-8")
        cls.field_contract = (
            ROOT / "references" / "field-output-contracts.md"
        ).read_text(encoding="utf-8")
        cls.source_contract = (
            ROOT / "references" / "source-coverage-and-writeback.md"
        ).read_text(encoding="utf-8")
        cls.manager_contract = (
            ROOT / "references" / "manager-360-and-leadership.md"
        ).read_text(encoding="utf-8")
        cls.workbook = (
            ROOT / "assets" / "performance-review-workbook.md"
        ).read_text(encoding="utf-8")

    def test_core_gates_are_mandatory(self):
        for phrase in (
            "识别目标表单",
            "报告来源覆盖",
            "确认评分状态",
            "职责地图",
            "双层输出",
        ):
            self.assertIn(phrase, self.skill)

    def test_improvement_contract_is_actionable(self):
        for phrase in (
            "观察到的情况",
            "协作或业务影响",
            "友好可执行建议",
            "预期收益或验证",
            "暂无明确待改进项",
        ):
            self.assertIn(phrase, self.field_contract)

    def test_source_coverage_requires_pagination(self):
        for phrase in (
            "has_more=false",
            "话题回复",
            "证据覆盖不完整",
            "字面量 `\\n`",
        ):
            self.assertIn(phrase, self.source_contract)

    def test_score_states_are_separated(self):
        for phrase in ("建议值", "用户确认", "工作稿", "正式提交"):
            self.assertIn(phrase, self.field_contract)

    def test_manager_review_keeps_attribution_and_cycle_boundaries(self):
        for phrase in (
            "上级管理动作",
            "用户或成员执行",
            "Demo",
            "周期后的消息",
            "不能倒写成周期内新增结果",
        ):
            self.assertIn(phrase, self.manager_contract)

    def test_manager_review_requires_current_leadership_form(self):
        for phrase in (
            "当期官方指南",
            "当前表单",
            "领导力原则",
            "通常 2–4 项",
        ):
            self.assertIn(phrase, self.manager_contract)

    def test_workbook_separates_peer_and_manager_parts(self):
        for phrase in (
            "Part 1｜同事 360° 环评",
            "Part 2｜直属上级 360° 环评",
            "**领导力原则：**",
            "领导力原则评语",
        ):
            self.assertIn(phrase, self.workbook)

    def test_public_readme_uses_non_identifying_examples(self):
        self.assertNotRegex(self.readme, r"(?m)^### 测试 \d+")
        self.assertNotRegex(
            self.readme,
            r"(?:bytedance\.(?:net|com)|larkoffice\.com|people\.bytedance)",
        )
        self.assertIn("虚构、最小化且不可回溯", self.readme)


if __name__ == "__main__":
    unittest.main()
