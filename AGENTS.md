# Working rules for IE M5 Capstone project repo

These rules apply to every person and every artificial intelligence (AI) tool working in this repository. Tools that read `AGENTS.md` load them at the start of each session.

## 1. Where things are

- `docs/archived/`: Archived files. Generally unimportant.
- `docs/assets/`: the location for all assets of the repo. E.g. images.
- `docs/project_info.md`: Includes details on the project, like dataset overview and IE4198 class detailed report and presentation.
- `docs/prompts/`: every prompt given to an AI tool for work in this repository, word for word, each with its date stamp.
- `docs/reports/`: the execution report written after each prompt, each with the time its execution finished, and research notes and re-checks.

From 6 November 2026, files in `docs/prompts/` and `docs/reports/` start with the date, so each folder lists them in the order the work happened. A file the build instructions name, such as `docs/reports/stage1_research.md`, keeps that name.

## 2. Every prompt is saved with a date stamp, and every prompt ends with a timestamped report

All times are Istanbul time, which is UTC+3: three hours ahead of Coordinated Universal Time (UTC).

1. **At the start of a task,** save the prompt you were given, word for word, as `docs/prompts/YYYY-MM-DD_NN_piece-X_topic.md`. The parts of the name are:
   - the date;
   - `NN`, two digits counting that day's prompts across all pieces, from 01;
   - the piece letter;
   - a short topic in lower case with hyphens.

   The date is the day the prompt was received, and `NN` follows the order in which that day's prompts are saved. A short note given to an AI tool before or between prompts is a prompt too.

   Every prompt opens with its own date stamp, written by whoever drafted it. Above the prompt, add a header whose first line is `Received: YYYY-MM-DD HH:MM (Istanbul, UTC+3)`, the moment you received it, taken from the system clock. Below it: the piece, who gave the prompt, and the AI tool and model that received it. A prompt must hold no secret and no real personal data. If one does, remove it, mark where you removed it, and say so in the report.
2. **When the execution finishes,** write the execution report in `docs/reports/` under the same name, with `_report` added before `.md`, using the template in section 3. Its first line under the title is the timestamp: `Finished: YYYY-MM-DD HH:MM (Istanbul, UTC+3)`, the moment the execution ended. Take the time from the system clock; never estimate it.
3. **Commit the prompt and the report** to the branch you are working on, and push them no later than the last push of the task. A task is not finished until its report is pushed.
4. **If a task stops early** (an error, a stop point, a question for the Director), the report is still written. It is timestamped when the task stopped, and it says where the task stopped and why.

## 3. The report template

```
# <Topic>: execution report

Finished: YYYY-MM-DD HH:MM (Istanbul, UTC+3)

- Started: YYYY-MM-DD HH:MM (Istanbul, UTC+3)
- Piece and branch:
- Prompt: docs/prompts/<file name>
- Who ran it, and the AI tool and model:
- Commits of the work (the report's own commit follows them):

## Summary
Two or three sentences: what was asked, what was done, and where it stopped.

## Files added or changed
| File | New or changed | Why |

## Choices made along the way
| Choice | Options considered | Chosen | Why |
Mark anything that needs the Director's ruling "For the Director".

## Checks
| Check | How it was measured (the command) | Result | Status |
Status is one of: Confirmed (measured, with the command and its result);
Built, not yet exercised; Deferred (out of scope, saying where it goes);
Failed (saying what happened).

## What went wrong
Including anything the prompt or the build instructions got wrong.

## Open items
| Item | Who acts (a piece, or the Director) |

## Commands run
Every command, in order. None on the server.
```

## 4. Rules for every prompt, report and change

- **Write for the whole team.** Use plain British English, and spell out every abbreviation the first time it appears. Use no internal codes.
- **No secrets.** No password, key, token or client secret, and nothing from a settings file, goes into code, a prompt, a report, a commit message or a pasted log. Report whether a value is set, never the value.
- **Made-up data only.** No real member, prospect or card appears in code, tests, prompts or reports.
- **The acting person.** Every server that calls the service layer, the stage 2 MCP server first, builds the acting person exactly as the web layer does, with their cleared-list entry, at every request, so that the cleared list, the Türkiye rule and the Türkiye view apply to it. A call without the entry fails closed.
- **One branch per piece,** plus short documents-only branches such as `docs-rules`. Each branch is merged into `dev`, and `dev` into `main`.
- **Say what went wrong.** A report that hides a failure costs more than the failure.
