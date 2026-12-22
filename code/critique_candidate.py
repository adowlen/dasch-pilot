#!/usr/bin/env python3
"""Run one DASCH candidate dossier through the Gemini Helium critique stage.

Usage:
    critique_candidate.py DOSSIER [--model gemini-helium] [--thinking xhigh]
                                  [--max-tokens 250000] [--timeout 1500]

DOSSIER is a Markdown or JSON file containing the candidate dossier (see
critique-stage.md for the required contents). The dossier is sent blind:
the system instructions are prompts/critique_prompt.md and the prompt is
the dossier alone, wrapped in a minimal header. Nothing else is added -
no commentary, no prior outcomes, no hint of a wanted verdict.

Route: free tier only, via the existing helper
~/workspace/custom-connectors/custom.google-gemini/bin/gemini.py
(connector custom.google-gemini). Model is pinned to gemini-helium at
xhigh thinking, mirroring the fanfiction critique invocation, and the
helper output's model_version is verified after the call.

Outputs, written next to the dossier:
    <stem>.assembled-prompt.md    the exact prompt file sent
    <stem>.gemini-response.json   the helper's raw JSON output
    <stem>.critique.md            the critique text, verbatim, with a
                                  short provenance header

Wrapper lesson (2026-11-18): a long Gemini call driven through an outer
exec wrapper can be reported as failed (the wrapper's connection dies at
~271s) while the response completes on disk. This script therefore
streams the helper's stdout straight into the .gemini-response.json file
and, on any failure or timeout, checks that file for a complete parseable
response before declaring failure. One free retry is made on a genuine
failure, matching the pipeline ladder; after that the candidate is
CRITIQUE BLOCKED and this script exits nonzero.
"""

import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

PROJECT = Path(__file__).resolve().parent.parent
HELPER = Path.home() / "workspace/custom-connectors/custom.google-gemini/bin/gemini.py"
SYSTEM_FILE = PROJECT / "prompts" / "critique_prompt.md"


def assemble_prompt(dossier_path: Path) -> str:
    text = dossier_path.read_text(encoding="utf-8")
    if dossier_path.suffix.lower() == ".json":
        text = "```json\n" + text + "\n```"
    return (
        "# Candidate dossier for adversarial critique\n\n"
        f"Dossier file: {dossier_path.name}\n\n"
        "Critique this dossier under your standing instructions. Your full "
        "reply, in the template, is the deliverable.\n\n"
        "---\n\n"
        + text
    )


def read_response(response_file: Path):
    """Return the parsed helper JSON if the file holds a complete one."""
    try:
        raw = response_file.read_text(encoding="utf-8").strip()
    except OSError:
        return None
    if not raw:
        return None
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        return None
    if isinstance(data, dict) and data.get("text"):
        return data
    return None


def run_once(prompt_file: Path, response_file: Path, args) -> dict | None:
    cmd = [
        sys.executable, str(HELPER), "call",
        "--model", args.model,
        "--thinking", args.thinking,
        "--system-file", str(SYSTEM_FILE),
        "--prompt-file", str(prompt_file),
        "--max-tokens", str(args.max_tokens),
    ]
    # Stream stdout to the response file so a killed wrapper still leaves
    # whatever the helper printed on disk.
    with open(response_file, "w", encoding="utf-8") as out:
        try:
            proc = subprocess.run(
                cmd, stdout=out, stderr=subprocess.PIPE,
                text=True, timeout=args.timeout,
            )
            rc = proc.returncode
            err = proc.stderr.strip()
        except subprocess.TimeoutExpired:
            rc, err = None, f"helper exceeded --timeout {args.timeout}s"
    data = read_response(response_file)
    if data is not None:
        return data
    print(f"attempt failed (rc={rc}): {err[:500]}", file=sys.stderr)
    return None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("dossier", type=Path)
    ap.add_argument("--model", default="gemini-helium")
    ap.add_argument("--thinking", default="xhigh")
    ap.add_argument("--max-tokens", type=int, default=250000)
    ap.add_argument("--timeout", type=int, default=1500,
                    help="per-attempt timeout in seconds (default 1500)")
    args = ap.parse_args()

    dossier = args.dossier.resolve()
    if not dossier.is_file():
        print(f"dossier not found: {dossier}", file=sys.stderr)
        return 2
    stem = dossier.with_suffix("")
    prompt_file = stem.with_name(stem.name + ".assembled-prompt.md")
    response_file = stem.with_name(stem.name + ".gemini-response.json")
    critique_file = stem.with_name(stem.name + ".critique.md")

    prompt_file.write_text(assemble_prompt(dossier), encoding="utf-8")

    data = None
    for attempt in (1, 2):
        data = run_once(prompt_file, response_file, args)
        if data is not None:
            break
        if attempt == 1:
            print("retrying once on the free tier...", file=sys.stderr)
            time.sleep(20)
    if data is None:
        # Final check of the on-disk response before declaring failure:
        # the wrapper artifact means a "failed" call may have completed.
        data = read_response(response_file)
    if data is None:
        print("CRITIQUE BLOCKED: no complete response after two free "
              "attempts; see the raw response file.", file=sys.stderr)
        return 1

    model_version = data.get("model_version") or data.get("model") or "unknown"
    header = [
        f"<!-- Critique of {dossier.name} via {HELPER.name}: "
        f"model_version={model_version}, finish_reason={data.get('finish_reason')}, "
        f"usage={json.dumps(data.get('usage') or {})} -->",
    ]
    if model_version != "gemini-helium":
        header.append(
            f"<!-- MODEL MISMATCH: expected gemini-helium, served by "
            f"{model_version}. This does not count as a Helium critique. -->")
    critique_file.write_text(
        "\n".join(header) + "\n\n" + data["text"].strip() + "\n",
        encoding="utf-8")
    print(json.dumps({
        "critique_file": str(critique_file),
        "model_version": model_version,
        "finish_reason": data.get("finish_reason"),
        "usage": data.get("usage"),
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
