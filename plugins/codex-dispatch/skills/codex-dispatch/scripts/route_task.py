#!/usr/bin/env python3

from __future__ import annotations

import argparse
import json
from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class Recommendation:
    route: str
    primary_model: str
    critical_path_owner: str
    primary_owns: list[str]
    workers: list[dict[str, str]]
    rationale: list[str]
    max_initial_workers: int
    independent_qa: bool
    workers_are_support: bool


def choose_route(
    *,
    kind: str,
    scope: str,
    value: str,
    ambiguity: str,
    risk: str,
    lanes: int,
    verification: str,
) -> Recommendation:
    if lanes < 1:
        raise ValueError("lanes must be at least 1")

    high_control = (
        value == "high"
        or ambiguity == "high"
        or risk == "high"
        or kind == "external"
        or (scope == "large" and lanes < 3)
    )
    needs_qa = (
        verification != "none"
        or value == "high"
        or risk in {"medium", "high"}
        or kind == "external"
    )

    if high_control:
        reasons = []
        if value == "high":
            reasons.append("high user value keeps the critical path with the selected primary")
        if ambiguity == "high":
            reasons.append("high ambiguity")
        if risk == "high":
            reasons.append("high consequence")
        if kind == "external":
            reasons.append("external side effect remains primary-owned")
        if scope == "large" and lanes < 3:
            reasons.append("large tightly coupled scope lacks independent lanes")
        workers = []
        if needs_qa:
            workers.append(
                {
                    "model": "applicable-worker-policy",
                    "fallback": "gpt-5.6-luna",
                    "effort": "low",
                    "role": "independent routine QA only",
                }
            )
        return Recommendation(
            route="control-plane",
            primary_model="selected",
            critical_path_owner="selected-primary",
            primary_owns=[
                "planning",
                "critical-path implementation",
                "hard decisions",
                "authorization",
                "integration",
                "acceptance",
            ],
            workers=workers,
            rationale=reasons,
            max_initial_workers=len(workers),
            independent_qa=bool(workers),
            workers_are_support=True,
        )

    if lanes >= 3:
        return Recommendation(
            route="multi-lane",
            primary_model="selected",
            critical_path_owner="selected-primary",
            primary_owns=["task graph", "critical path", "integration", "acceptance"],
            workers=[
                {
                    "model": "applicable-worker-policy",
                    "fallback": "gpt-5.6-luna-or-terra",
                    "effort": "low",
                    "role": "bounded non-critical lane or QA",
                }
            ],
            rationale=["three or more independent non-high-control lanes"],
            max_initial_workers=min(lanes, 4),
            independent_qa=needs_qa,
            workers_are_support=True,
        )

    if (
        scope == "tiny"
        and value == "low"
        and ambiguity == "low"
        and risk == "low"
        and lanes == 1
        and verification != "e2e"
    ):
        return Recommendation(
            route="direct",
            primary_model="selected",
            critical_path_owner="selected-primary",
            primary_owns=["execution", "minimal readback", "acceptance"],
            workers=[],
            rationale=["dispatch overhead exceeds the bounded task"],
            max_initial_workers=0,
            independent_qa=False,
            workers_are_support=True,
        )

    if scope == "small" and value == "low" and ambiguity == "low" and risk == "low":
        return Recommendation(
            route="pit-crew",
            primary_model="selected",
            critical_path_owner="selected-primary",
            primary_owns=["mission card", "acceptance"],
            workers=[
                {
                    "model": "applicable-worker-policy",
                    "fallback": "gpt-5.6-luna",
                    "effort": "low",
                    "role": "bounded low-value execution",
                }
            ],
            rationale=["small, clear, low-risk work fits one cheap worker"],
            max_initial_workers=1,
            independent_qa=False,
            workers_are_support=True,
        )

    workers = [
        {
            "model": "applicable-worker-policy",
            "fallback": "gpt-5.6-terra",
            "effort": "low",
            "role": "bounded routine implementation",
        }
    ]
    route = "builder"
    if needs_qa:
        workers.append(
            {
                "model": "applicable-worker-policy",
                "fallback": "gpt-5.6-luna",
                "effort": "low",
                "role": "independent routine QA",
            }
        )
        route = "builder-plus-qa"
    return Recommendation(
        route=route,
        primary_model="selected",
        critical_path_owner="selected-primary",
        primary_owns=["requirements", "integration", "acceptance"],
        workers=workers,
        rationale=["standard scoped work permits bounded support delegation"],
        max_initial_workers=len(workers),
        independent_qa=needs_qa,
        workers_are_support=True,
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Recommend the cheapest capable Codex Dispatch route."
    )
    parser.add_argument(
        "--kind",
        choices=["explain", "read", "change", "diagnose", "external"],
        required=True,
    )
    parser.add_argument(
        "--scope", choices=["tiny", "small", "medium", "large"], required=True
    )
    parser.add_argument("--value", choices=["low", "medium", "high"], required=True)
    parser.add_argument(
        "--ambiguity", choices=["low", "medium", "high"], required=True
    )
    parser.add_argument("--risk", choices=["low", "medium", "high"], required=True)
    parser.add_argument("--lanes", type=int, default=1)
    parser.add_argument(
        "--verification", choices=["none", "targeted", "e2e"], default="targeted"
    )
    parser.add_argument("--json", action="store_true", dest="as_json")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    try:
        result = choose_route(
            kind=args.kind,
            scope=args.scope,
            value=args.value,
            ambiguity=args.ambiguity,
            risk=args.risk,
            lanes=args.lanes,
            verification=args.verification,
        )
    except ValueError as error:
        raise SystemExit(str(error)) from error

    payload = asdict(result)
    if args.as_json:
        print(json.dumps(payload, indent=2))
    else:
        print(f"route: {result.route}")
        print(f"primary model: {result.primary_model}")
        print(f"critical path: {result.critical_path_owner}")
        print(f"initial worker cap: {result.max_initial_workers}")
        print(f"independent QA: {'yes' if result.independent_qa else 'no'}")
        print("rationale: " + "; ".join(result.rationale))
        for worker in result.workers:
            print(f"worker: {worker['model']} {worker['effort']} - {worker['role']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
