## Owner's decisions (2026-11-29)

| # | Question | Decision |
|---|---|---|
| 1 | On failure, what can the user do? | **Retry only; the full ribbon stays hidden** until setup succeeds (option A). |
| 2 | What does "setup finished" mean? | **Everything the add-in must download has arrived**: icons, metadata, data and the required assets — not icons alone. Wider than option A. |
| 3 | When is a slow download a failure? | **When progress stops**: no file or byte progress for N seconds, under an overall ceiling (option A). |

Consequences for the build:

- Decision 2 makes the setup group's progress cover every required download lane, not only the icon lane, so the bar needs one total across lanes. The build defines that list explicitly (which lanes and assets are "required") and tests it; a required add-in update keeps outranking the setup message, as today.
- Decision 3 replaces the fixed 30 s backstop reveal during a first run. The proposed numbers (about 30 s without progress, about 3 min overall) are starting points to confirm with a throttled-network test, not settled values.
- The setup group's words and states go through the Supabase-based design reference before they are built.
