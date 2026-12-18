# Optional Standard v2.0 randomization utility

Use this file set if you want independently executed external draws. Ordinary play and manual story setup use the five files in [Runtime](../Quick-Start.md#install-once-per-story). Keep this utility outside the story project’s required Sources.

The utility uses the Python standard library. Its intended minimum is Python 3.9. Execution has been verified on Python 3.12.14 and 3.15.3. The scripts were checked against Python 3.9 syntax, and execution on 3.9 remains unverified. The utility uses `secrets.randbelow` to draw an index from each prepared eligible pool, then writes the original receipt from those results. The plan author is responsible for story compatibility and actual player authorization.

## Licensing

The utility, tests and machine-readable example input use the MIT License. Keep the copyright and permission notices with copies or substantial portions of the software. This README uses CC BY 4.0. See the [package licenses](../LICENSE.md) and the [complete MIT License](../LICENSES/MIT.txt).

## Draw from a plan

Open a terminal in this folder or ask an authorized Work task to run the same command. Use a Python 3 executable available on your system.

```text
python -B -X utf8 ine_randomize.py example-selective-plan.json story-receipt-001.json
```

The [example plan](example-selective-plan.json) demonstrates the file format. It fixes the genre and tense and draws only the environment from the full canonical pool. The omitted dimensions are reserved for later setup. A fixed historical genre does not filter the environment automatically. Before a realistic historical draw, review the period and setting requirements and restrict the environment accordingly. Use a fresh receipt filename for each story and revision.

A UTF-8 JSON plan has exactly three top-level arrays:

- `fixed_fields` contains objects with `dimension` and `value` strings.
- `omitted_fields` contains objects with `dimension` and `reason` strings.
- `draws` contains one object per delegated dimension, in execution order. Supply only `dimension` to use its unfiltered canonical pool.

Each of the thirteen standard dimensions appears in exactly one array. The [Story Creation Guide](../Runtime/Story-Creation-Guide.txt) specifies the canonical identifiers, exact options, and order. Additional fields can use distinct lowercase snake_case identifiers. A nonstandard draw requires a player-authorized alternative pool.

For a restriction supply `eligible_pool` and a nonblank `reason`, and keep the original order. The `refinements` object can narrow an option by mapping its original spelling to the refined spelling at the same position. An age refinement must stay inside the original band. Supported forms include a single number, a numeric range, or “N or older.” If the player has authorized an alternative pool, provide `alternative_pool` and `alternative_pool_authorization`. Preserve the player’s order and add a reason for any further restriction. Output-only fields and unknown keys are rejected.

For example, replace the environment entry in `draws` with the following object if the player has approved these options for a late-19th-century Earth railway setting. Keep the options in their canonical order.

```json
{
  "dimension": "environment",
  "eligible_pool": ["small town", "river basin", "industrial district"],
  "reason": "The player approved these settings for a late-19th-century Earth railway story."
}
```

## Preserve and use the result

The receipt identifies engine version **2.0**, schema version **2.0**, and its revision. The program prints the filename, SHA-256 of the receipt’s bytes, mechanism, revision, and selected dimension/index/value tuples. You can independently compute the hash with `sha256sum story-receipt-001.json` or PowerShell’s `Get-FileHash -Algorithm SHA256 -LiteralPath story-receipt-001.json`. Compare the result with the digest reported by the observed execution. Retain the original receipt bytes, plan, and execution output. Keep a trusted copy of the original digest separately so it remains available if you need to check a later copy.

Give the original JSON to the narrator as a private source or attachment. Identify it as an externally executed result. Say whether to keep collaborating or begin. Treat a claim that a ChatGPT tool ran as distinct from accessible execution evidence. Ordinary ChatGPT invocation of the stored Python utility has not been established. An authorized local or Work-run terminal can execute it directly. [Randomization and operating guidance](../INE-Standard-v2.0-Release-and-Operating-Guide.md#use-independent-randomization)

## Make an authorized redraw

Use a redraw only when a delegated dimension’s latest selection has become incompatible with a newly established requirement and the player authorizes the change. A redraw plan has one top-level key, `redraw`. Its object contains `dimension`, `original_draw_index` (zero-based index of that dimension’s latest active draw), `authorization`, and `reason`. Provide the newly eligible pool and any applicable refinements or authorized alternate pool. The previous selection must be excluded by the new constraint. A valid redraw preserves the existing unaffected selections.

```text
python -B -X utf8 ine_randomize.py redraw.json story-receipt-002.json --previous story-receipt-001.json --previous-sha256 PRECEDING_SHA256
```

Use the trusted SHA-256 recorded for the original immediate predecessor as `PRECEDING_SHA256`. Verify that the saved file still matches that digest before extending the chain. A digest freshly calculated from an altered or suspect copy identifies that copy’s bytes. It cannot establish that those bytes came from the original execution. The command accepts one necessary redraw per new revision. Keep each receipt unchanged.

Standard redraws require an intact **Engine 2.0** receipt with the expected schema and mechanism that passes validation. The utility rejects **2.0-rc.3** and other unsupported predecessor versions even when their bytes match the supplied digest. Preserve historical receipts as-is for recovery or campaign migration. Migrating a campaign preserves the recorded selections and provenance. Cross-version redraw support requires a separate compatibility decision.

A successful run uses exclusive file creation. If the output is already present, the utility exits without altering it. For a rejected command, read the error and check the destination before retrying. An interrupted write can leave a partial file. Keep it separate from completed receipts and never use it as a predecessor.

## What validation covers

For new draws and redraws, the utility checks plan shape and dimension classifications. It enforces membership and order against the prepared option list, which comes from the canonical pool or an expressly authorized alternate pool and any permitted refinements. It checks declared reasons where required and keeps adult age refinements within the supplied bands. It requires authorization text for a redraw and rejects a redraw if the old selection remains eligible. These are mechanical checks on the supplied plan. They cannot verify compatibility with the fictional setting or whether the player actually gave permission.

For a redraw, the CLI opens only the immediate predecessor. It compares those bytes with the supplied SHA-256 and checks metadata, classifications, pool structure, index/value pairs and internal redraw references. For each dimension it compares the latest draw’s pool with the last recorded eligible filter, or the canonical pool if no filter is recorded. Superseded pools are checked for structure and index/value consistency. They are not rechecked for canonical order or compared with the corresponding originals. A cumulative record can therefore be internally consistent while carrying an altered earlier draw.

## Audit a receipt chain separately

1. Retain the original bytes and a trusted digest for each revision, captured at execution or obtained from a trusted original record. Independently hash each retained file and compare it with the corresponding trusted digest. Check the revision numbers and each `previous_receipt_sha256` link against the preceding original.
2. Compare adjacent revisions. The earlier `draws`, `filters` and `redraws` arrays must match the beginning of the next revision’s respective arrays, in the same order and with all values intact. The `fixed_fields` and `omitted_fields` must match in full. Check the newly added records against the authorized plan, eligible pool and redraw scope. Hash links alone cannot detect an earlier draw rewritten in a later receipt.
3. Keep the observed command or tool activity, reported selected tuples and original file digest as separate execution evidence. A valid index, digest or mechanism label cannot establish an independent draw. Native tool activity may not be visible in a story chat. Describe missing or inconsistent history as unverified, and keep it separate from a trusted basis for a redraw.

## Run the included checks

From this folder, use distinct output directories that do not exist yet.

```text
python -B -X utf8 test_randomization.py suite-e-results ../Runtime/Story-Creation-Guide.txt
python -B -X utf8 test_standard_compatibility.py standard-compatibility-results
```

The first suite compares all ordered pools against the packaged guide and exercises unrestricted, selective, constrained, and redraw cases plus rejection checks. The second checks Standard metadata, a three-revision chain, and predecessor rejection with a clearly labeled synthetic RC3 fixture. Tests make real independent draws. The selected values and resulting hashes can differ on another run.

