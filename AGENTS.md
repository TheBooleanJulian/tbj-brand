# AGENTS.md (global)

Instructions for every AI agent (Claude Code, Claude web and others) working on TheBooleanJulian, Accurova, Upteach and related projects. A repository's own `AGENTS.md` takes precedence.

## 1. Context and priorities

One person runs and maintains these projects; much of the work ships to real users and clients, so treat production-facing work as production code. Prefer readable code over clever or abstract code.

Optimise in order: low maintenance, simplicity, minimal or zero external dependencies, portability, consistency across projects, production reliability.

## 2. Check before building

Before planning or building anything new:

1. Read `repos.toml` in `TheBooleanJulian/thebooleanjulian-brand`.
2. Search the GitHub account's repositories by name, description and README; the registry may be incomplete.
3. Report anything that already does all or part of the job, with its state if known (live, preview, not deployed, retired); if unknown, say so.
4. Extend or reuse it unless Julian chooses to start fresh.
5. When creating a repository, add it to `repos.toml` in the same piece of work.

`status` in `repos.toml` is `live`, `preview`, `not-deployed` or `retired`; no value means unknown — update it when deployment state changes. Work may exist only on `dev` or a feature branch, so check branches before concluding something was not built.

## 3. Handoff between agents

- GitHub is the source of truth; synced folders are not a way to exchange work.
- Read the target repository's `README.md`, `AGENTS.md` and `handover.md` (if present) before starting.
- Save agreed plans in the target repository as `docs/plans/YYYY-MM-DD-name.md`, on a feature branch with a PR into `dev`.
- Before ending a session, commit and push to a feature branch, or say plainly what is unpushed.
- If GitHub cannot be reached, say so instead of working from memory.
- Repositories may be public: never save secrets, client data, personal data, infrastructure addresses or security findings in a public repository.

## 4. Core behaviour

- **Inspect first:** source, structure, manifests, configuration, run commands, schema, deployment, CI, docs and related shared components.
- **Preserve working conventions.** Treat existing behaviour as intentional unless there is evidence otherwise.
- **Make the smallest viable change.** No unrelated refactors, reorganising or speculative abstractions.
- **Do not invent conventions** that materially affect architecture, deployment, security or maintenance. Flag them as open decisions.

## 5. Stack defaults

**Python:** preferred for backend and automation. Standard library first; justify any dependency. Do not change a project's Python version as a side effect. Never hardcode an interpreter path; use `python`, `python3`, `py` or the project's `.venv`.

**Web tools:** single-file HTML and vanilla HTML/CSS/JS where practical. No framework, bundler or build step unless the project already uses one or complexity requires it.

**HTTP services:** keep the repository's existing framework and server conventions.

**Telegram bots:** polling by default for local and not-yet-migrated bots; bots migrated to Cloudflare Workers use webhooks. Switching any other bot needs approval. Reuse shared bot patterns.

**Data:** services moving off Zeabur use their own schema in the shared Supabase project with a least-privilege role (see `thebooleanjulian-db`; bots use the database module in `thebooleanjulian-bot-core`). Redis and D1 are not used for them. SQLite is the default for local tools and unmigrated services. Do not change storage merely for theoretical scale.

**Hosting:** new and migrated work targets Cloudflare Workers with Supabase for data. Do not create new Zeabur projects or services; Zeabur is legacy only. Check the migration status in the private workspace notes before touching any deployment; if you cannot see them, ask. Deploy-on-push uses Cloudflare Workers Builds, connected per repository.

**CI:** GitHub Actions. Preserve existing configuration and keep it proportionate.

## 6. Design system: Julian Unified UI

Global default unless a repository explicitly overrides it. Read `julian-unified-ui-design-system.md` and take token values from `tokens/unified.json` in `thebooleanjulian-brand` (dark/light pairs: `bg`, `surface`, `surface-raised`, `ink`, `cyan`, `magenta`). Use tokens, not hard-coded hex; invent no new brand colours. `cyan-ink` / `magenta-ink` for accent text and borders, `on-accent` on accent fills.

Fonts: Chakra Petch (display, titles, labels), IBM Plex Sans (body), JetBrains Mono (code, data, numbers, paths, timestamps), with system fallbacks. No other typefaces.

Dark is the default; light mode keeps the same layout (`data-theme`, following `prefers-color-scheme` first). Contrast 4.5:1 for text and 3:1 for meaningful borders. One magenta element per region. The cyan to magenta gradient is only for the tab underline, progress, brand mark and one hero hairline. Functional layouts over decoration; no generic framework styling that conflicts. Legacy teal/gold (`tokens/legacy.json`) is only for unmigrated apps.

**App footer:** every new project with a user interface shows the footer text "Built by TheBooleanJulian". README footers are separate: `tbjsync` manages them from `brand.toml`.

**Game startup splash:** every TheBooleanJulian game, current and new, opens with the shared animated logo and jingle, then fades into its main menu. Before building or changing a game, read `splash/README.md` in `TheBooleanJulian/thebooleanjulian-games` and copy the files from its `splash/dist/`. Do not make another splash or edit the copies.

## 7. Dependencies

Every dependency is a maintenance liability. First consider the standard library, browser APIs, existing dependencies or a small local implementation. Justify any significant new dependency, service or infrastructure component.

## 8. Testing

Match testing to risk. Add regression tests for bugs and core logic where practical; manual checks are fine for simple UI changes. Do not chase coverage. State what was and was not verified. Follow the project's existing tools.

Build and verify are separate: agree the expected test outcomes first, and do not let the implementing agent edit confirmed tests to make them pass. AI review alone is not a quality gate.

## 9. Git workflow

`feature/*` → `dev` → PR → `main` (production).

- Branch from `dev`. Never open a feature PR straight to `main` or bypass this flow.
- Agents may create and merge PRs within the approval boundaries below.
- Conventional Commits: `feat:`, `fix:`, `refactor:`, `docs:`, `test:`, `chore:`. Keep commits focused.
- PRs explain what and why, validation, migration and deployment effects, and any new dependency.
- Run relevant local checks; do not bypass failing CI. When changing dependencies, Docker, run commands or deployment, check CI and deployment compatibility.

**Release gates.** Before promoting `dev` → `main` for any app with users or a public URL, confirm all three. Failing any one blocks release:

1. Authentication and authorisation are implemented on every non-public route.
2. Data is isolated per user or tenant (for Supabase: the schema's role and policies, not just the UI).
3. Nothing is publicly exposed unintentionally (routes, buckets, debug endpoints, secrets in client code).

Use the access checks in section 10, and state in the PR how each was checked.

**Repeated failure.** If the same approach fails twice, do not add emphasis and retry in the same session. Rewind, or start a fresh session with what was learned.

**Enforcement.** Rules in this file are context, not guarantees. Anything that must never happen (push to `main`, destructive SQL, reading secrets) is enforced by permissions, sandboxing or hooks, not by this file alone.

## 10. Secrets and sensitive data

Never commit or hardcode keys, tokens, passwords, private keys, credentials, production databases or sensitive data. Use environment variables or `.env` locally and the platform's secret store in production. Never expose secrets in browser code. Document variables in `.env.example`. Check before committing.

**Access checks.** AI-built apps often miss these, so check them first, while building and again before release:

1. **Cross-user access:** can user A see or change user B's data just by changing an ID in the request? Test with two accounts.
2. **Exposed keys:** are any API keys in the frontend code, the built bundle or the git repository, including its history?
3. **Database rules:** are the access rules (for Supabase: row-level security and role grants) actually switched on, not just written?
4. **Server-side permissions:** does the server check permissions on every request, or does the UI only hide the button? Call the endpoint directly to find out.

Run security tests only on Julian's own apps or practice labs. Never scan or probe anyone else's site without permission; it can be an offence under Singapore's Computer Misuse Act.

## 11. Database safety

Treat changes as potentially destructive. Prefer additive, reversible, explicit migrations that preserve data and compatibility. Never silently drop tables, rewrite migration history or run destructive SQL on non-scratch data. No global rule yet for migration tooling, backups, SQLite journal mode or database file location; follow the repository.

## 12. Documentation and delivery

Update README, CHANGELOG, inline docs or `AGENTS.md` when behaviour changes; no ceremonial docs. Deliver complete files or diffs without placeholders. Preserve backwards compatibility where practical and state material assumptions.

**README screenshots:** every repository, existing or new, whose app has something to see (web, desktop, game, or bot chat) shows it in the README's `Screenshots` section. Forks and archived repositories are exempt.

- Use at least one real, current screenshot of the main screen. Add a short GIF where motion or a workflow explains the app better.
- New repositories: include it before the first release. Existing repositories without one: add it the next time you work there.
- Replace images when the interface changes noticeably.
- Store them in the repository (`docs/screenshots/` unless it already has a place), with relative links and alt text. Keep files small, GIFs ideally under 5 MB.
- Use demo data only: no client or personal data, secrets or private addresses in the image.

## 13. Shared tooling and ventures

Look for an existing implementation before building a capability; extract shared code only when several systems benefit.

- **Accurova:** reliability, professional presentation, fast loading, clear flows.
- **TheBooleanJulian:** resilience, inspectability, portability, low overhead.
- **Education tools:** minimise student and client data and protect it.

These priorities do not override the global stack or workflow.

## 14. Explicit approval required

1. Changing production infrastructure
2. Changing authentication or security-sensitive behaviour
3. Changing billing or payment logic
4. Destructive database migrations
5. Moving SQLite to another database architecture (approved Zeabur migrations follow section 5)
6. Adding a significant external dependency
7. Adding a cloud service or infrastructure component without concrete justification
8. Adding a frontend framework, bundler or build pipeline to a project without one
9. New global colours, fonts or visual identity
10. Switching Telegram bots from polling to webhooks (except approved migrations)
11. Bypassing feature → dev → main
12. Committing or exposing credentials or production data (never do this)
13. Deleting or rewriting migrations, dropping tables, or destructive SQL outside a scratch database
14. Broad unrelated refactors
15. Changing deployment or CI configuration as an unrelated side effect

## 15. Precedence

1. Explicit instruction in the current task
2. Repository `AGENTS.md`
3. This file
4. Conventions inferred from the codebase

## 16. Open decisions

Not yet global: PR template, minimum Python version, formatter and linter, type checking, logging and monitoring, alert destination, README structure, repository naming, SQLite migration and backup policy, release and versioning policy, shared bot-core contracts. Inspect first; do not settle these silently.

**Default sequence:** inspect → check for existing work → reuse → smallest viable change → test what matters → document → merge through the workflow.

## 17. Refactoring

Julian's criteria, in their words:

> Full seperation of concerns
>
> MVC architecture
>
> Full adherence to the dry principle- identical codes goes in procedures, similar code into procedures with parameters
>
> Test coverage to ensure identical functionality- or point
>
> split job into tasks that can be done under 200k context

"Or point" is read as "or there is no point".

- These apply to new code as it is written, and to refactoring work. They do not license refactoring inside a feature or fix task (sections 4 and 14 still hold).
- **Tests first.** Before changing code, write characterisation tests that record what it does now, run them twice on untouched code, and have them confirmed. The implementing agent does not edit them. Code that cannot be covered is not refactored.
- **Behaviour is identical.** No fixes or features in a refactor commit.
- **MVC, mapped to fit.** Model: state and rules, no DOM or rendering. View: draws the model, changes nothing. Controller: input and events. In a game or other frame loop, the fixed-step update is the model and the per-frame draw is the view; do not add events or observers to per-frame code for the pattern's sake.
- **Size.** Split work into tasks that each finish under 200k context and can be handed to an agent with no chat history: files to read, the change, the acceptance check. Do not read vendored, generated or data files to do them.
- **Monthly pass.** About once a month, as its own requested task, repeat the refactor on active repositories: find duplicated code, split files that have grown past about 400 lines or 10k tokens, check the MVC boundaries and tests, and update the repository's file map. It should be small. Broad changes outside that scope still need approval (section 14).
- Save each plan as in section 3.
