# Codex and Claude kickoff brief

Use [AGENTS.md](../../AGENTS.md) for shared rules and [START_CODEX.md](../../START_CODEX.md) to start a session. Pick one [backlog item](07_Delivery_Roadmap.md) and check the [latest evidence](../evidence/desktop-probes.md) before repeating work.

## Example task intake

**B03 · M0 S1 · FR-01 · D-03 · T01** — Can a selected source escape its authorized folder?

1. Inspect [the desktop probe](../../research/feasibility/desktop_probe.py) and [its tests](../../tests/test_desktop_probe.py). Limit the experiment to synthetic fixtures.
2. Verify the three-file fixture first. Then add a directory link from one input to a synthetic folder outside both inputs. Instrument reads to confirm the inventory rejects the link before opening its target. Check that all contents remain unchanged.
3. Record Windows junction and macOS symlink results separately against [T01](10_Validation_and_Acceptance_Plan.md). Mark untested cases explicitly. Keep [D-03](09_Decision_and_Risk_Register.md) open until the remaining access cases have evidence.

## Example handoff from the existing probes

- **Passed on Windows 11 x64.** The desktop probe found one exact pair, exported two same-name originals safely and preserved all three inputs. The preference probe counted six explicit synthetic responses after filtering. No human study or training ran.
- **Pending.** The link experiment above, real picker and drop behavior, sync placeholders, packaging and scale still need [M0 evidence](03_Feasibility_Assessment.md). Report the command, fixture, OS, observed outcome and next unresolved case in the [evidence record](../evidence/desktop-probes.md).
