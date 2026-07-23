from pathlib import Path
import unittest


ROOT = Path(__file__).parents[1]


class SkillContractTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        cls.field_contract = (
            ROOT / "references" / "field-output-contracts.md"
        ).read_text(encoding="utf-8")
        cls.source_contract = (
            ROOT / "references" / "source-coverage-and-writeback.md"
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


if __name__ == "__main__":
    unittest.main()
