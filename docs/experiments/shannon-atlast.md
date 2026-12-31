# Signal Lamp · Same Codex task in two workspaces
<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["shannon-atlast","t3-code","ffmpeg"],"case_id":"shannon-atlast"} -->

[Film and edit decisions](../productions/shannon-atlast.md) · [Shannon Atlast 0.2.46](https://github.com/royjulien/shannon-atlast/releases/tag/v0.2.46) · [T3 Code 0.1.18](https://github.com/pingdotgg/t3code/releases/tag/v0.1.18)

## What changes when the model stays the same?

One paired trial on Apple Silicon. A disposable repository contained a button starting at OFF. Its broken handler always wrote ON. The first click therefore concealed the bug. Use separate test sign-ins and restrict access to work drives. Restore the original handler between runs. Keep the same Codex CLI 0.171.0, GPT-6.3 Astra Medium and instructions. Change only lamp.js, run node test.cjs and report two output lines. An earlier operator edit in the T3 terminal served only as a control.

| Version | First two clicks | Click ten | Difference from baseline |
| --- | --- | --- | --- |
| Original | ON, ON | ON | None |
| Shannon | ON, OFF | OFF | One line |
| T3 Code | ON, OFF | OFF | One line |

The saved patches matched byte for byte. Each fix checked the current text before choosing the opposite state. After the simulated-button tests, load the three handlers in separate Chromium frames and click each button ten times. The independent replay matched all 30 browser states. Both fixes alternated throughout. Reuse this check for small state transitions where a single successful click can hide a regression.

## What the recording showed

- Shannon surfaced simultaneous pending requests in its sidebar. Terminal artwork also appeared in the Codex preview. T3 showed the patch beside the answer, useful for inspecting a one-file change.
- The Mac repeatedly brought Shannon forward during sign-in. [The launch code](https://github.com/royjulien/shannon-atlast/blob/v0.2.46/Sources/Shannon/App/AppDelegate.swift#L131-L133) explains activation at startup. Later interruptions remain unattributed. Window sampling used a separate debug build with the background flag and nine SwiftUI macro declarations expanded into environment keys. Release behavior in the background remains unverified.
- Restrictions interfered with the command runner. Shannon required separate approvals, while T3 had broader permissions inside the same outer boundary. Exclude elapsed time from the comparison. The initial terminal failure cleared when the test terminal restrictions were adjusted.
- Gemini CLI 0.74.1 reached authorization but the service refused the individual login method. See [Google’s retirement notice](https://developers.google.com/gemini-code-assist/docs/deprecations/code-assist-individuals). Claude Code was checked offline. Only Codex completed the assignment.
- The original disk image matched its published digest and passed local signature checks. This limited pilot did not establish production safety, project profile separation or concurrent editing behavior.

## Choosing a workspace

| Task | Choice | What to check |
| --- | --- | --- |
| Fix a small bug with Codex, review the changed line or record a walkthrough of the patch | T3 Code | Keep the answer and diff visible together. Run the independent test before accepting the change. |
| Find out which of several sessions needs attention | Shannon Atlast, isolated trial only | Check the queue against the open sessions. Read the full request before granting access. Terminal art can obscure the preview. |
| Record while another app needs keyboard focus | Prefer the tested T3 browser capture for patch reviews | Retest focus on a distributed Shannon build before relying on unattended capture. |
| Two agents editing related files or separation of real browser accounts | Undecided | Use synthetic files and test identities first. Neither capability follows from the toggle result. |

Keep Shannon as a reference without a standing installation. Use matched permissions for any timing comparison.

## Queued retest after a substantial update

Waiting for a materially updated distribution after 0.2.46. Record the build and relevant changes first. This is a plan, with no new trial counted.

1. Establish a baseline with one session at a time. On a clean test Mac environment, record the foreground app during launch, sign-in, ordinary work and approval prompts. Keep credentials off camera. Distinguish initial activation from later focus changes.
2. Run Codex and Claude Code concurrently in separate synthetic worktrees. Bind each chat to a separate disposable Chrome profile with sync off. Open the same local test page with distinct test identities and a different saved marker in each profile. Never import personal profiles. If either agent is unavailable, record a partial test.
3. Give each agent a different edit. Keep one waiting for permission while the other completes. Switch chats, reorder sessions and reopen the project. Verify the browser identity, saved marker, changed file and approval destination at each transition. Stop on any cross-session action.
4. Compare notification previews with the actual requests. Check whether a changed file opens beside its conversation and compare the displayed patch with the worktree diff. Record missing or truncated previews and any unexpected focus changes.
5. Keep profile isolation, concurrent editing, focus and patch review as separate results. Retain sanitized full-display footage and a timestamped event log. Compare with T3 Code only where the task and permissions match.
