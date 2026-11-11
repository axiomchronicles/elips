"""Capture both existing baselines; equality is stability evidence, never parity truth."""

import argparse
from collections import Counter, defaultdict
from contextlib import contextmanager, nullcontext
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import signal
import subprocess
import sys
import xml.etree.ElementTree as ET


def utc():
    return datetime.now(timezone.utc).isoformat()


def write_json(path, value):
    temporary = path.with_suffix(path.suffix + ".pending")
    temporary.write_text(json.dumps(value, indent=2) + "\n")
    temporary.replace(path)


def default_state():
    candidates = [Path.cwd() / ".agentic", Path(__file__).absolute().parents[1]]
    candidates += [p for p in Path(__file__).absolute().parents if p.name == ".agentic"]
    for candidate in candidates:
        if (candidate / "build" / "p0-build").is_dir():
            return candidate.absolute()
    return candidates[0].absolute()


class DuplicateTestIdentity(RuntimeError):
    """Repeated JUnit identities make before/after outcomes ambiguous."""


def junit(path):
    cases = []
    seen = set()
    for case in ET.parse(path).getroot().iter("testcase"):
        identity = (case.get("classname", ""), case.get("name", ""))
        if identity in seen:
            raise DuplicateTestIdentity("Duplicate JUnit identity " + json.dumps(identity) + " in " + str(path))
        seen.add(identity)
        status = "passed"
        if case.find("failure") is not None or case.find("error") is not None:
            status = "failed"
        elif case.find("skipped") is not None:
            status = "skipped"
        cases.append((*identity, status))
    return sorted(cases)


def counts(cases):
    counter = Counter(case[2] for case in cases)
    return {key: counter[key] for key in ("passed", "failed", "skipped")}


def mypy_diagnostics(text):
    return sorted(line for line in text.splitlines() if re.match(r"^.+:\d+: error: ", line))


@contextmanager
def gpu_lock(state, name):
    lock = state / "gpu-lock"
    try:
        lock.mkdir()
    except FileExistsError as error:
        owner = lock / "owner"
        detail = owner.read_text()[:500] if owner.is_file() else "owner file absent"
        raise RuntimeError("GPU lock is occupied; command NOT EXECUTED: " + detail) from error
    owner = lock / "owner"
    owner_text = json.dumps({"agent": "orchestrator-full-regression", "pid": os.getpid(), "command": name}) + "\n"
    try:
        owner.write_text(owner_text)
        yield
    finally:
        if owner.exists():
            if owner.read_text() != owner_text:
                raise RuntimeError("GPU lock owner changed unexpectedly; refusing to remove it")
            owner.unlink()
        lock.rmdir()


def copy_current_source(source, runtime, manifest_file):
    files = os.fsdecode(subprocess.check_output(["git", "-C", str(source), "ls-files", "-z"])).split("\0")
    manifest = []
    for relative in filter(None, files):
        if relative.startswith(".agentic/"):
            continue
        original = source / relative
        if not original.is_file():
            continue
        copied = runtime / relative
        copied.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(original, copied)
        digest = hashlib.sha256(original.read_bytes()).hexdigest()
        if hashlib.sha256(copied.read_bytes()).hexdigest() != digest:
            raise RuntimeError("Source changed during byte-identical copy: " + relative)
        manifest.append({"path": relative, "sha256": digest})
    write_json(manifest_file, manifest)


def plans(state, source, logs, label):
    for backend, fixture, build_name in (("cpu", "p0-build", "cpu"), ("metal", "p0-metal-resume", "metal")):
        base = state / "build" / "p0-metal-resume" / "regression" / backend
        runtime = state / "build" / "p0-metal-resume" / "regression" / label / (backend + "-runtime-tree")
        runtime.mkdir(parents=True)
        copy_current_source(source, runtime, logs / (backend + "-source-manifest.json"))
        # Keep the lexical venv path; resolve() would invoke the global interpreter.
        python = str(state / "build" / fixture / "python-venv" / "bin" / "python")
        original = state / "logs" / fixture
        env = os.environ.copy()
        env.update(PYTHONPATH=str(runtime / "bindings" / "python"), PYTHONDONTWRITEBYTECODE="1")
        configure = ["cmake", "-S", str(source), "-B", str(base), "-G", "Ninja", "-DCMAKE_BUILD_TYPE=RelWithDebInfo", "-DBUILD_TESTING=ON", "-DELIPS_ENABLE_METAL=" + ("ON" if backend == "metal" else "OFF"), "-DELIPS_ENABLE_CUDA=OFF", "-DELIPS_ENABLE_ROCM=OFF", "-DELIPS_ENABLE_PYTHON=ON", "-DPYTHON_EXECUTABLE=" + python, "-DPython_EXECUTABLE=" + python, "-DELIPS_PYTHON_OUTPUT_DIR=" + str(runtime / "bindings" / "python" / "elips")]
        commands = [
            ("configure", configure, source, None, 0, 600),
            ("build", ["cmake", "--build", str(base), "--parallel", "3"], source, None, 0, 900),
            ("ctest", ["ctest", "--test-dir", str(base), "--output-on-failure", "--output-junit", "JUNIT", "--timeout", "120", "-j", "1"], source, original / ("cpu-run-1.xml" if backend == "cpu" else "metal-run-1.xml"), 0, 1800),
            ("python", [python, "-m", "pytest", "tests/python", "-vv", "-ra", "--junitxml=JUNIT", "-o", "cache_dir=" + str(logs / (backend + "-pytest-cache"))], runtime, original / "python-run-1.xml", 1 if backend == "cpu" else 0, 600),
            ("doctests", [python, "-m", "pytest", "--doctest-modules", "bindings/python/elips", "-q", "-ra", "--junitxml=JUNIT", "-o", "cache_dir=" + str(logs / (backend + "-pytest-cache"))], runtime, original / "python-doctests.xml", 1, 180),
            ("mypy", [python, "-m", "mypy", "--strict", "--cache-dir", str(logs / (backend + "-mypy-cache")), "elips"], runtime / "bindings" / "python", original / "python-typecheck.txt", 1, 180),
        ]
        for kind, argv, cwd, baseline, expected, timeout in commands:
            name = backend + "-" + kind
            output = logs / (name + ".xml") if kind in ("ctest", "python", "doctests") else None
            argv = [part.replace("JUNIT", str(output)) for part in argv]
            yield dict(name=name, backend=backend, kind=kind, argv=argv, cwd=cwd, baseline=baseline, expected=expected, timeout=timeout, junit=output, env=env, gpu=backend == "metal" and kind in ("ctest", "python", "doctests"))


def verify_source_unchanged(source, logs):
    current = os.fsdecode(subprocess.check_output(["git", "-C", str(source), "ls-files", "-z"])).split("\0")
    current = {p for p in current if p and not p.startswith(".agentic/") and (source / p).is_file()}
    for backend in ("cpu", "metal"):
        manifest = json.loads((logs / (backend + "-source-manifest.json")).read_text())
        if current != {row["path"] for row in manifest}:
            raise RuntimeError("Tracked source inputs changed during regression")
        for row in manifest:
            if hashlib.sha256((source / row["path"]).read_bytes()).hexdigest() != row["sha256"]:
                raise RuntimeError("Source changed during regression; results cannot certify merged source: " + row["path"])


def compare_cases(actual, original):
    before, after = defaultdict(list), defaultdict(list)
    for classname, name, status in original:
        before[(classname, name)].append(status)
    for classname, name, status in actual:
        after[(classname, name)].append(status)
    regressions, improvements = [], []
    for identity in sorted(before.keys() | after.keys()):
        old, new = sorted(before[identity]), sorted(after[identity])
        name = "::".join(identity)
        for first, last in zip(old, new):
            if first != last:
                event = {"test": name, "from": first, "to": last}
                (improvements if last == "passed" else regressions).append(event)
        regressions.extend({"test": name, "from": status, "to": "removed"} for status in old[len(new):])
        for status in new[len(old):]:
            event = {"test": name, "from": "new", "to": status}
            (improvements if status == "passed" else regressions).append(event)
    if len(actual) < len(original):
        regressions.append({"test_count_decreased": [len(original), len(actual)]})
    if counts(actual)["failed"] > counts(original)["failed"]:
        regressions.append({"failure_count_increased": [counts(original)["failed"], counts(actual)["failed"]]})
    return regressions, improvements


def execute(plan, state, logs):
    output = logs / (plan["name"] + ".txt")
    selected_env = {key: plan["env"][key] for key in ("PYTHONPATH", "PYTHONDONTWRITEBYTECODE", "MTL_DEBUG_LAYER", "MTL_SHADER_VALIDATION") if key in plan["env"]}
    row = dict(name=plan["name"], kind=plan["kind"], command=plan["argv"], cwd=str(plan["cwd"]), environment=selected_env, start=utc(), log=str(output), gpu_lock=plan["gpu"], baseline=str(plan["baseline"]) if plan["baseline"] else None, expected_baseline_exit=plan["expected"], exit_code=None, execution_error=None, timed_out=False)
    with output.open("w") as capture:
        capture.write(json.dumps(row) + "\n")
        capture.flush()
        try:
            with gpu_lock(state, plan["name"]) if plan["gpu"] else nullcontext():
                process = subprocess.Popen(plan["argv"], cwd=plan["cwd"], env=plan["env"], stdout=capture, stderr=subprocess.STDOUT, start_new_session=True)
                try:
                    row["exit_code"] = process.wait(timeout=plan["timeout"])
                except subprocess.TimeoutExpired:
                    row["timed_out"] = True
                    os.killpg(process.pid, signal.SIGTERM)
                    try:
                        process.wait(timeout=5)
                    except subprocess.TimeoutExpired:
                        os.killpg(process.pid, signal.SIGKILL)
                        process.wait()
                    row["termination_returncode"] = process.returncode
                    row["exit_code"] = 124
        except (OSError, RuntimeError) as error:
            row["execution_error"] = str(error)
        capture.write("\nRESULT " + json.dumps({key: row[key] for key in ("exit_code", "execution_error", "timed_out")}) + "\n")
    row["end"] = utc()
    row["matches_recorded_baseline"] = row["exit_code"] == plan["expected"] and not row["execution_error"] and not row["timed_out"]
    row["full_command_green"] = row["exit_code"] == 0 and not row["execution_error"] and not row["timed_out"]
    row.update(regressions=[], improvements=[])
    try:
        if plan["baseline"]:
            row["baseline_sha256"] = hashlib.sha256(plan["baseline"].read_bytes()).hexdigest()
        if plan["junit"]:
            actual, original = junit(plan["junit"]), junit(plan["baseline"])
            row.update(junit=str(plan["junit"]), counts=counts(actual), test_count=len(actual), baseline_counts=counts(original))
            row["matches_recorded_baseline"] = bool(row["matches_recorded_baseline"] and actual == original)
            row["full_command_green"] = bool(row["full_command_green"] and actual and not row["counts"]["failed"] and not row["counts"]["skipped"])
            row["regressions"], row["improvements"] = compare_cases(actual, original)
            result_exit = (8 if plan["kind"] == "ctest" else 1) if row["counts"]["failed"] else 0
            if row["exit_code"] != result_exit:
                row["regressions"].append({"unexpected_exit": row["exit_code"]})
            write_json(logs / (plan["name"] + "-status-map.json"), actual)
        elif plan["kind"] == "mypy":
            actual = mypy_diagnostics(output.read_text())
            original = mypy_diagnostics(plan["baseline"].read_text())
            row.update(diagnostics=actual, baseline_diagnostics=original)
            row["matches_recorded_baseline"] = bool(row["matches_recorded_baseline"] and actual == original)
            normalize = lambda lines: Counter(re.sub(r":\d+: error: ", ": error: ", line, count=1) for line in lines)
            new, old = normalize(actual), normalize(original)
            row["regressions"] = list((new - old).elements())
            row["improvements"] = list((old - new).elements())
            terminal = re.search(r"Found (\d+) errors? in .+files?", output.read_text())
            valid = (row["exit_code"] == 0 and not actual and "Success: no issues found" in output.read_text()) or (row["exit_code"] == 1 and terminal is not None and int(terminal.group(1)) == len(actual))
            row["full_command_green"] = bool(row["full_command_green"] and valid and not actual)
            if not valid:
                row["regressions"].append("mypy did not emit a complete recognized result")
        elif not row["full_command_green"]:
            row["regressions"].append("configure/build did not complete successfully")
    except (OSError, ET.ParseError, DuplicateTestIdentity) as error:
        row["result_parse_error"] = str(error)
        row["result_parse_error_type"] = type(error).__name__
        row["matches_recorded_baseline"] = row["full_command_green"] = False
        row["regressions"].append({"result_parse_error": type(error).__name__, "detail": str(error)})
        with output.open("a") as capture:
            capture.write("\nRESULT_PARSE_ERROR " + json.dumps({"type": type(error).__name__, "detail": str(error)}) + "\n")
    return row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("label", help="new evidence directory label; existing labels are refused")
    parser.add_argument("--state", type=Path, help="absolute .agentic state path")
    parser.add_argument("--source", type=Path, help="absolute current merged source; defaults to STATE.parent")
    args = parser.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", args.label):
        parser.error("label must be a simple name, without path components")
    if args.state and not args.state.is_absolute():
        parser.error("--state must be absolute")
    if args.source and not args.source.is_absolute():
        parser.error("--source must be absolute")
    state = args.state.absolute() if args.state else default_state()
    source = args.source.absolute() if args.source else state.parent
    logs = state / "logs" / "orchestrator" / "full-regression" / args.label
    logs.parent.mkdir(parents=True, exist_ok=True)
    logs.mkdir()  # Never overwrite previous evidence or baseline fixtures.
    rows = []
    summary = dict(state=str(state), source=str(source), start=utc(), planned_commands=12, test_commands=8, results=rows, full_suite_green=False, baseline_unchanged=False, regression_free=False, error=None)
    write_json(logs / "results.json", summary)
    try:
        for plan in plans(state, source, logs, args.label):
            row = execute(plan, state, logs)
            rows.append(row)
            with (logs / "commands.jsonl").open("a") as ledger:
                ledger.write(json.dumps(row) + "\n")
            write_json(logs / "results.json", summary)
            print(json.dumps(row), flush=True)
            if row["execution_error"] or row["timed_out"] or plan["kind"] in ("configure", "build") and not row["full_command_green"]:
                summary["error"] = "Execution interrupted; remaining commands NOT EXECUTED"
                break
        if len(rows) == 12 and summary["error"] is None:
            verify_source_unchanged(source, logs)
    except (OSError, RuntimeError, StopIteration, subprocess.CalledProcessError) as error:
        summary["error"] = str(error)
    complete = len(rows) == 12 and summary["error"] is None
    summary.update(end=utc(), baseline_unchanged=complete and all(row["matches_recorded_baseline"] for row in rows), full_suite_green=complete and all(row["full_command_green"] for row in rows), regression_free=complete and not any(row["regressions"] for row in rows))
    write_json(logs / "results.json", summary)
    print(json.dumps({key: summary[key] for key in ("baseline_unchanged", "regression_free", "full_suite_green", "error")}), flush=True)
    # Zero means no regression against recorded outcomes, not a green suite or parity.
    return 2 if summary["error"] else 0 if summary["regression_free"] else 1


if __name__ == "__main__":
    sys.exit(main())
