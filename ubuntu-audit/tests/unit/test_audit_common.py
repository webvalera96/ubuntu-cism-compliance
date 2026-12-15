import os
import sys
import unittest

PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MODULE_UTILS_DIR = os.path.join(PROJECT_DIR, "module_utils")
if MODULE_UTILS_DIR not in sys.path:
    sys.path.insert(0, MODULE_UTILS_DIR)

import audit_common  # noqa: E402


def make_check(cid="1.1", mode="match", command="echo ok", patterns=None, title="Test check"):
    return {
        "id": cid,
        "title": title,
        "mode": mode,
        "command": command,
        "patterns": patterns if patterns is not None else ["ok"],
    }


class EvaluateTests(unittest.TestCase):
    def test_match_required_pattern_found(self):
        status, reason = audit_common.evaluate("match", ["ok"], "ok")
        self.assertEqual(status, "PASS")
        self.assertEqual(reason, "все условия выполнены")

    def test_match_forbidden_pattern_found(self):
        status, reason = audit_common.evaluate("match", ["!bad"], "bad output")
        self.assertEqual(status, "FAIL")
        self.assertEqual(reason, "сработал запрещающий шаблон: !bad")

    def test_match_required_pattern_missing(self):
        status, reason = audit_common.evaluate("match", ["needed"], "other")
        self.assertEqual(status, "FAIL")
        self.assertEqual(reason, "не найден обязательный шаблон: needed")

    def test_match_uses_posix_bracket_expression(self):
        status, _ = audit_common.evaluate("match", ["[[:space:]]value"], "a value")
        self.assertEqual(status, "PASS")

    def test_match_without_patterns_is_review(self):
        status, reason = audit_common.evaluate("match", [], "anything")
        self.assertEqual(status, "REVIEW")
        self.assertEqual(reason, "для режима match не заданы шаблоны")

    def test_match_invalid_ere_is_review(self):
        status, reason = audit_common.evaluate("match", ["("], "anything")
        self.assertEqual(status, "REVIEW")
        self.assertIn("ошибка ERE в шаблоне [(]", reason)

    def test_empty_pass(self):
        status, reason = audit_common.evaluate("empty", [], "  \n\t")
        self.assertEqual(status, "PASS")
        self.assertEqual(reason, "вывод пустой")

    def test_empty_fail(self):
        status, reason = audit_common.evaluate("empty", [], "data")
        self.assertEqual(status, "FAIL")
        self.assertEqual(reason, "вывод не пустой")

    def test_self_fail_wins_over_pass(self):
        status, reason = audit_common.evaluate("self", [], "PASS then FAIL")
        self.assertEqual(status, "FAIL")
        self.assertEqual(reason, "в выводе команды обнаружен FAIL")

    def test_self_pass(self):
        status, reason = audit_common.evaluate("self", [], "overall PASS")
        self.assertEqual(status, "PASS")
        self.assertEqual(reason, "в выводе команды обнаружен PASS")

    def test_self_ambiguous(self):
        status, reason = audit_common.evaluate("self", [], "nothing obvious")
        self.assertEqual(status, "REVIEW")
        self.assertEqual(reason, "в выводе нет однозначного PASS/FAIL")

    def test_manual_always_review(self):
        status, reason = audit_common.evaluate("manual", [], "anything")
        self.assertEqual(status, "REVIEW")
        self.assertEqual(reason, "требуется ручная проверка по описанию/политике организации")

    def test_unknown_mode_review(self):
        status, reason = audit_common.evaluate("other", [], "anything")
        self.assertEqual(status, "REVIEW")
        self.assertEqual(reason, "неизвестный режим оценки: other")


class RunCheckTests(unittest.TestCase):
    def test_result_contract_and_success(self):
        result = audit_common.run_check(
            make_check(cid="4.1"),
            timeout=5,
            table_id="4",
        )
        expected_keys = {
            "id",
            "title",
            "table_id",
            "status",
            "reason",
            "mode",
            "patterns",
            "command",
            "returncode",
            "stdout",
            "stderr",
            "timed_out",
            "timestamp",
            "hostname",
            "platform",
        }
        self.assertEqual(set(result), expected_keys)
        self.assertEqual(result["id"], "4.1")
        self.assertEqual(result["table_id"], "4")
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["returncode"], 0)
        self.assertIn("ok", result["stdout"])
        self.assertFalse(result["timed_out"])

    def test_nonzero_return_does_not_fail_module(self):
        result = audit_common.run_check(
            make_check(command="echo missing; exit 3", patterns=["missing"]),
            timeout=5,
        )
        self.assertEqual(result["returncode"], 3)
        self.assertEqual(result["status"], "PASS")

    def test_stderr_is_captured_and_combined(self):
        result = audit_common.run_check(
            make_check(command="echo out; echo err >&2", mode="match", patterns=["out", "err"]),
            timeout=5,
        )
        self.assertEqual(result["status"], "PASS")
        self.assertIn("out", result["stdout"])
        self.assertIn("err", result["stderr"])

    def test_locale_and_working_directory(self):
        result = audit_common.run_check(
            make_check(
                command="printf '%s|%s|%s' \"$LC_ALL\" \"$LANG\" \"$PWD\"",
                mode="match",
                patterns=["C\\|C\\|/"],
            ),
            timeout=5,
        )
        self.assertEqual(result["status"], "PASS")

    def test_timeout(self):
        result = audit_common.run_check(
            make_check(command="echo partial; sleep 3", mode="empty"),
            timeout=1,
        )
        self.assertEqual(result["status"], "REVIEW")
        self.assertEqual(result["reason"], "команда не завершилась за 1 с")
        self.assertTrue(result["timed_out"])
        self.assertEqual(result["returncode"], -1)
        self.assertIn("TIMEOUT", result["stderr"])

    def test_batch_isolates_failing_check(self):
        checks = [
            make_check(cid="a", command="echo ok", patterns=["ok"]),
            make_check(cid="b", command="echo nope", patterns=["ok"]),
            make_check(cid="c", command="echo ok", patterns=["ok"]),
        ]
        results = audit_common.run_batch(checks, timeout=5, table_id="1")
        self.assertEqual([r["id"] for r in results], ["a", "b", "c"])
        self.assertEqual([r["status"] for r in results], ["PASS", "FAIL", "PASS"])

    def test_validate_check_rejects_bad_definitions(self):
        with self.assertRaises(ValueError):
            audit_common.validate_check({"mode": "manual", "command": "true"})
        with self.assertRaises(ValueError):
            audit_common.validate_check({"id": "1", "mode": "manual"})
        with self.assertRaises(ValueError):
            audit_common.validate_check(
                {"id": "1", "mode": "manual", "command": "true", "patterns": "not-a-list"}
            )


if __name__ == "__main__":
    unittest.main()
