from pathlib import Path
import importlib.util
import unittest


SCRIPT = Path(__file__).parents[1] / "scripts" / "validate_review_draft.py"
SPEC = importlib.util.spec_from_file_location("validator", SCRIPT)
VALIDATOR = importlib.util.module_from_spec(SPEC)
assert SPEC.loader
SPEC.loader.exec_module(VALIDATOR)


VALID_DRAFT = """\
# 2026 年中绩效工作稿
## 重点工作产出
### 项目
已核验结果。
## 自评
### 业务产出
建议档位：M+
#### 待改进的
1. 当前差距；下一步验证。
## 360° 环评
### 同事
业务产出：M+
字节范：M
## 待补证与口径说明
无。
## 最终验收
- [x] 已完成。
"""

VALID_MANAGER_DRAFT = VALID_DRAFT.replace(
    "## 360° 环评\n### 同事\n业务产出：M+\n字节范：M",
    "## Part 1｜同事 360° 环评\n### 同事\n业务产出：M+\n字节范：M\n"
    "## Part 2｜直属上级 360° 环评\n### 上级\n"
    "业务产出：M+\n字节范：M+\n领导力原则：M+",
)


class ValidatorTest(unittest.TestCase):
    def test_valid_draft(self):
        self.assertEqual(VALIDATOR.validate(VALID_DRAFT), [])

    def test_literal_newline_and_unstructured_improvement(self):
        draft = VALID_DRAFT.replace("1. 当前差距；下一步验证。", "建议继续提升。")
        draft += "\\n"
        issues = VALIDATOR.validate(draft)
        self.assertTrue(any("字面量" in issue for issue in issues))
        self.assertTrue(any("待改进项" in issue for issue in issues))

    def test_no_improvement_is_allowed(self):
        draft = VALID_DRAFT.replace("1. 当前差距；下一步验证。", "暂无明确待改进项。")
        self.assertEqual(VALIDATOR.validate(draft), [])

    def test_peer_and_manager_parts_are_valid(self):
        self.assertEqual(VALIDATOR.validate(VALID_MANAGER_DRAFT), [])


if __name__ == "__main__":
    unittest.main()
