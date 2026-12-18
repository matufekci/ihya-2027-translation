#!/usr/bin/env python3
"""Validate a Gemini 4 Neon 10-page trial manifest without third-party packages."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

EXPECTED_TASKS = 10
VALID_STATUSES = {
    "BLOCKED_SOURCE", "PENDING", "IN_PROGRESS", "NEEDS_HUMAN_REVIEW",
    "VERIFIED", "DONE", "FAILED_RETRYABLE", "FAILED_FINAL",
}
OUTPUT_FIELDS = (
    "raw_ocr_drive_file_id",
    "diplomatic_arabic_drive_file_id",
    "normalized_arabic_drive_file_id",
    "turkish_translation_drive_file_id",
    "term_proposals_drive_file_id",
    "ocr_error_report_drive_file_id",
    "page_qc_report_drive_file_id",
)


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def _nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def validate_manifest(data):
    errors = []
    if not isinstance(data, dict):
        return ["manifest root must be an object"]

    if data.get("schema_version") != "1.0.0":
        errors.append("schema_version must be 1.0.0")
    if data.get("project_id") != "ihya-2027-translation":
        errors.append("project_id does not match the parent project")
    if data.get("lane") != "GEMINI_4_NEON":
        errors.append("lane must be GEMINI_4_NEON")
    if data.get("source_system") != "Google Drive":
        errors.append("source_system must remain Google Drive")
    if data.get("is_template") is not True:
        errors.append("this repository artifact must remain a template (is_template=true)")

    model = data.get("model")
    if not isinstance(model, dict) or model.get("model_id") != "gemini-4-neon":
        errors.append("model.model_id must be gemini-4-neon")

    tasks = data.get("page_tasks")
    if not isinstance(tasks, list) or len(tasks) != EXPECTED_TASKS:
        errors.append(f"page_tasks must contain exactly {EXPECTED_TASKS} slots")
        return errors

    ids, keys, slots = set(), set(), set()
    for index, task in enumerate(tasks, 1):
        label = f"page_tasks[{index}]"
        if not isinstance(task, dict):
            errors.append(f"{label} must be an object")
            continue

        task_id = task.get("task_id")
        if not isinstance(task_id, str) or not re.fullmatch(r"IHYA-G4N-PILOT-[0-9]{3}", task_id):
            errors.append(f"{label}.task_id has an invalid format")
        elif task_id in ids:
            errors.append(f"duplicate task_id: {task_id}")
        else:
            ids.add(task_id)

        slot = task.get("slot")
        if type(slot) is not int or not 1 <= slot <= EXPECTED_TASKS:
            errors.append(f"{label}.slot must be an integer from 1 to 10")
        elif slot in slots:
            errors.append(f"duplicate slot number: {slot}")
        else:
            slots.add(slot)

        status = task.get("status")
        if status not in VALID_STATUSES:
            errors.append(f"{label}.status is invalid")

        attempts = task.get("attempts")
        max_attempts = task.get("max_attempts")
        if type(attempts) is not int or type(max_attempts) is not int:
            errors.append(f"{label} attempts and max_attempts must be integers")
        elif attempts < 0 or max_attempts < 1 or max_attempts > 3 or attempts > max_attempts:
            errors.append(f"{label} retry count is outside the allowed range")

        key = task.get("idempotency_key")
        if not _nonempty(key):
            errors.append(f"{label}.idempotency_key must be non-empty")
        elif key in keys:
            errors.append(f"duplicate idempotency_key: {key}")
        else:
            keys.add(key)

        source = task.get("source_binding")
        if not isinstance(source, dict):
            errors.append(f"{label}.source_binding must be an object")
            source = {}
        source_values = (
            source.get("drive_file_id"),
            source.get("page_number"),
            source.get("image_file_id"),
            source.get("image_sha256"),
        )
        all_unbound = all(value is None for value in source_values)
        fully_bound = (
            _nonempty(source_values[0])
            and type(source_values[1]) is int and source_values[1] >= 1
            and _nonempty(source_values[2])
            and isinstance(source_values[3], str)
            and re.fullmatch(r"[a-fA-F0-9]{64}", source_values[3]) is not None
        )

        outputs = task.get("outputs")
        if not isinstance(outputs, dict):
            errors.append(f"{label}.outputs must be an object")
            outputs = {}
        all_outputs_empty = all(outputs.get(field) is None for field in OUTPUT_FIELDS)
        all_outputs_present = all(_nonempty(outputs.get(field)) for field in OUTPUT_FIELDS)

        if status == "BLOCKED_SOURCE":
            if not all_unbound:
                errors.append(f"{label}: BLOCKED_SOURCE task must not contain partial source binding")
            if task.get("stage") != "WAITING_FOR_SOURCE":
                errors.append(f"{label}: BLOCKED_SOURCE task must wait for source")
            if not all_outputs_empty:
                errors.append(f"{label}: unbound source slot must not claim output artifacts")
        elif status in {"PENDING", "IN_PROGRESS", "NEEDS_HUMAN_REVIEW", "VERIFIED", "DONE", "FAILED_RETRYABLE", "FAILED_FINAL"}:
            if not fully_bound:
                errors.append(f"{label}: active task requires Drive file ID, page number, image file ID and SHA-256")
        if status in {"VERIFIED", "DONE"} and not all_outputs_present:
            errors.append(f"{label}: {status} requires all seven verified Drive artifact IDs")
        if status == "DONE" and task.get("stage") != "COMPLETE":
            errors.append(f"{label}: DONE requires stage COMPLETE")

        if not isinstance(task.get("notes"), str):
            errors.append(f"{label}.notes must be a string")

    if slots != set(range(1, EXPECTED_TASKS + 1)):
        errors.append("slots must cover each integer from 1 to 10 exactly once")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path, help="path to trial manifest JSON")
    args = parser.parse_args()
    try:
        with args.manifest.open("r", encoding="utf-8") as stream:
            data = json.load(stream, object_pairs_hook=_unique_object)
        errors = validate_manifest(data)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"INVALID: {exc}", file=sys.stderr)
        return 2

    if errors:
        print("INVALID:")
        for error in errors:
            print(f"- {error}")
        return 1

    blocked = sum(1 for task in data["page_tasks"] if task["status"] == "BLOCKED_SOURCE")
    print(f"VALID: {len(data['page_tasks'])} unique slots; {blocked} blocked for source binding.")
    print("No OCR, translation, Drive operation or Gemini API call was performed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
