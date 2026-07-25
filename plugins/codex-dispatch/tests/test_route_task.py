import importlib.util
import itertools
import sys
import unittest
from pathlib import Path


ROUTER_PATH = (
    Path(__file__).parents[1]
    / "skills"
    / "codex-dispatch"
    / "scripts"
    / "route_task.py"
)
SPEC = importlib.util.spec_from_file_location("codex_dispatch_route_task", ROUTER_PATH)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("unable to load route_task.py")
ROUTER = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = ROUTER
SPEC.loader.exec_module(ROUTER)


def recommend(**overrides):
    inputs = {
        "kind": "change",
        "scope": "medium",
        "value": "medium",
        "ambiguity": "low",
        "risk": "low",
        "lanes": 1,
        "verification": "targeted",
    }
    inputs.update(overrides)
    return ROUTER.choose_route(**inputs)


class RouteTaskTests(unittest.TestCase):
    def assert_selected_primary(self, result):
        self.assertEqual(result.primary_model, "selected")
        self.assertEqual(result.critical_path_owner, "selected-primary")
        self.assertTrue(result.workers_are_support)

    def test_high_value_always_keeps_control_plane(self):
        dimensions = itertools.product(
            ["explain", "read", "change", "diagnose", "external"],
            ["tiny", "small", "medium", "large"],
            ["low", "medium", "high"],
            ["low", "medium", "high"],
            [1, 2, 3, 4, 5],
            ["none", "targeted", "e2e"],
        )
        for kind, scope, ambiguity, risk, lanes, verification in dimensions:
            with self.subTest(
                kind=kind,
                scope=scope,
                ambiguity=ambiguity,
                risk=risk,
                lanes=lanes,
                verification=verification,
            ):
                result = recommend(
                    kind=kind,
                    scope=scope,
                    value="high",
                    ambiguity=ambiguity,
                    risk=risk,
                    lanes=lanes,
                    verification=verification,
                )
                self.assertEqual(result.route, "control-plane")
                self.assertIn("critical-path implementation", result.primary_owns)
                self.assert_selected_primary(result)

    def test_external_high_risk_and_high_ambiguity_precede_parallelism(self):
        cases = [
            {"kind": "external", "lanes": 5},
            {"risk": "high", "lanes": 5},
            {"ambiguity": "high", "lanes": 5},
        ]
        for case in cases:
            with self.subTest(case=case):
                result = recommend(value="low", **case)
                self.assertEqual(result.route, "control-plane")
                self.assert_selected_primary(result)

    def test_multi_lane_requires_three_independent_non_high_control_lanes(self):
        result = recommend(value="low", lanes=3)
        self.assertEqual(result.route, "multi-lane")
        self.assert_selected_primary(result)
        tightly_coupled = recommend(
            scope="large",
            value="low",
            lanes=1,
            verification="e2e",
        )
        self.assertEqual(tightly_coupled.route, "control-plane")
        self.assert_selected_primary(tightly_coupled)

    def test_verification_none_does_not_emit_qa_worker(self):
        result = recommend(verification="none")
        self.assertEqual(result.route, "builder")
        self.assertFalse(result.independent_qa)
        self.assertEqual(len(result.workers), 1)
        self.assertNotIn("QA", result.workers[0]["role"])
        self.assert_selected_primary(result)

    def test_targeted_verification_emits_consistent_qa_worker(self):
        result = recommend(verification="targeted")
        self.assertEqual(result.route, "builder-plus-qa")
        self.assertTrue(result.independent_qa)
        self.assertEqual(len(result.workers), 2)
        self.assertIn("QA", result.workers[1]["role"])
        self.assert_selected_primary(result)

    def test_low_value_small_work_uses_pit_crew(self):
        result = recommend(
            scope="small",
            value="low",
            ambiguity="low",
            risk="low",
            verification="none",
        )
        self.assertEqual(result.route, "pit-crew")
        self.assertEqual(result.workers[0]["model"], "applicable-worker-policy")
        self.assert_selected_primary(result)

    def test_only_low_value_tiny_work_runs_directly(self):
        direct = recommend(
            scope="tiny",
            value="low",
            ambiguity="low",
            risk="low",
            verification="none",
        )
        self.assertEqual(direct.route, "direct")
        self.assert_selected_primary(direct)
        medium_value = recommend(
            scope="tiny",
            value="medium",
            ambiguity="low",
            risk="low",
            verification="none",
        )
        self.assertNotEqual(medium_value.route, "direct")
        self.assert_selected_primary(medium_value)

    def test_invalid_lane_count_fails_closed(self):
        with self.assertRaisesRegex(ValueError, "at least 1"):
            recommend(lanes=0)


if __name__ == "__main__":
    unittest.main()
