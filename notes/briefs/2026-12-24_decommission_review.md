# Brief: what can be switched off (24 Dec 2026)

**Asked for by the author** (24 Dec 2026): "recommend decommission anything i / we havent used in a while (eg the
railway instance for the progress bar page and the railway instance for the visualization which is currently fine
with just being an artifact)". Housekeeping, not research; it serves no target in `notes/target.md`.

**You recommend. You switch off, delete, stop, archive and change NOTHING.** No Railway service, variable, volume,
bucket or deployment is touched; no scheduled task, session, Drive file or environment setting is changed. The
author decides from your list.

**Inventory to make**
1. Railway: every project and service on the account (relay with the progress page, playground / visualization,
   scratch store with its Postgres and bucket, anything else). For each: what it is for, last deployment, recent
   request or log activity if the tools show it, current monthly cost or usage if shown, and what in this
   repository still calls it (search `tools/`, `web/`, `notes/briefs/`, CLAUDE.md, `~/.relay/env` variable NAMES
   only). The scratch store is in active use by workers (CLAUDE.md "Keep the tables"); check that and say so.
2. Scheduled tasks on the account (list only).
3. Cloud sessions of this project that are finished and could be archived (list with titles; do not archive).
4. The environment's allowed-hosts list: hosts added for one-off jobs that are no longer needed (list only).
5. Drive, literature folder and its readable subfolder: files that the INDEX marks "safe to delete", older
   unverified copies superseded by "(verified)" ones, stray uploads (list with titles; never trash).
6. Repository: large or dead directories nothing refers to (list only; "negative results are kept, not deleted").
7. Scratch store: bulk files that were one-off (for example the split parts of one paper put there on 23 Dec);
   note there is no delete route.

**For each item** give: keep / switch off / archive; what would break; how to bring it back; saving if known.
Rank by saving and by risk. Say what you could not see.

**Secrets.** Never print, commit or send a token, password, connection string or variable value. Variable names
only. Do not repeat the author's email address or any personal detail.

**Limits.** No subagents needed; at most 2. Under an hour. If you hit the usage limit, stop and report.

**Output.** `notes/decommission_review_24dec.md` (no secrets, no Drive ids), pushed to
claude/youthful-keller-1aenwz, and a short report to the helm by send_message to @parent.
