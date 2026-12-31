# consultationlist development

See the [project README](./README.md) for the concept and editing workflow.

## Technology stack

- **Frontend:** Vue 3 with TypeScript and plain CSS.
- **Appointment display:** Frontend sorting by date, consultant name and time.
- **Date picker:** Native HTML `<input type="date">`.
- **Backend:** Django REST Framework (DRF).
- **Live updates:** Poll the schedule every 10 seconds initially, with a possible socket connection (e.g. WebSocket) later.
- **Deployment:** Docker containers, with a new image for each release.

## Maintainability

Keep the test suite small and give new contributors a short guide.

- **Backend tests (pytest):** Editors can change rows, but viewers cannot write through the API. Concurrent updates and deletions must not overwrite changes made since the editor loaded a row. Reject double bookings for the same consultant, date and start time, including concurrent requests.
- **Frontend test (Vitest):** Verify automatic sorting and updates after editing date, time or consultant. Test row validation, cancellation, save failures and conflicts. Start with manual browser checks for the native date picker.
- **Fixtures:** Use one small, deterministic API-shaped frontend dataset for local fixture mode and reuse it in Vitest tests when needed. The frontend dataset may be TypeScript or JSON. Use fixed IDs, dates and times, several rows to exercise sorting, equal date/time values and populated and empty optional fields. Keep the shared dataset valid and clone it before each test or store initialization; construct invalid cases in individual tests. Use a separate Django-format seed fixture for local API testing, without adding a conversion framework. Keep pytest independent using the existing appointment factory. Never use real consultation records.
- **CI:** Run pytest, Vitest and `vue-tsc --noEmit`. Add regression tests when bugs reveal gaps rather than aiming for exhaustive coverage.
- **Contributor guide:** Explain how to use the frontend fixtures and load the Django seed fixture, run the app and tests locally, understand row saving and conflict handling, and add an appointment field from Django through to Vue.

## Implementation plan

### Phase 1: Foundation

- [x] Decide on the [technology stack](#technology-stack).
- [x] Set up the repository structure, local development environment and basic CI.
- [x] Define the hardcoded table structure and the data model.
- [x] Build the backend API for listing, adding, editing and deleting rows.
  - [x] test: catch regressions in appointment API creation
- [x] Add role handling for local accounts without SSO. Only members of the `editor` group can edit; other authenticated users are read-only viewers and need no separate group.
  - [x] feat(consultations): restrict appointment writes to editors

### Phase 2: Frontend and row editing

#### Phase 2.1: Frontend and staging

- [ ] Build the read-only table for viewers and an editable table for editors. Sort appointments in the frontend by date, consultant name and time. Editors save or cancel changes per row; saved changes are immediately available to viewers. There is no list-wide edit mode, lock or inactivity timeout.
  - [x] chore(frontend): establish a runnable foundation for the appointment UI — Set up Vue 3, TypeScript, Pinia, plain CSS and Vitest.
  - [x] ci: catch backend and frontend regressions before changes land — Add Vitest and `vue-tsc --noEmit` to CI as soon as the frontend foundation exists.
  - [x] feat(frontend): let viewers read the consultation schedule — Define API-shaped appointment types and render fictional hardcoded appointments in an accessible read-only table with fixed columns and an empty state.
  - [x] refactor(frontend): centralize saved rows for a consistent table state — Move the hardcoded appointments into a Pinia store without changing the table's behavior or making API calls.
  - [x] feat(frontend): make fictional appointments reusable for local UI testing demo mode — Keep the deterministic frontend dataset in TypeScript or JSON so it can be reused in Vitest tests, and add explicit demo mode, enabled with `VITE_DEMO_MODE=true npm run dev`. Initialize Pinia from a clone and show a "Demo data — saves are in memory" banner. Bypass real API calls in this mode; never silently substitute fixtures after an API failure. Keep fixture mode out of production and its data separate from real appointments.
  - [x] feat(frontend): keep the consultation schedule in order — Sort a copy of the saved appointments by date, consultant name and time, with the appointment ID as the final tie-breaker. Do not change the stored order. Test sorting and ties.
  - [ ] feat(frontend): let editors change individual appointments — Show editable fields and per-row Save and Cancel controls only to editors; provide a development-only viewer/editor switch for demo mode. Keep unsaved values separate from the saved row; Cancel restores that row, and typing must not change saved data. Validate and save one row at a time in memory, keeping invalid values visible with errors until corrected or cancelled. Reject a duplicate consultant, date and start time in demo mode. Disable conflicting controls during a save and prevent duplicate submissions. Apply the same sorting rules to displayed rows: changes to date, time or consultant update the display without changing saved data or losing input focus. Test editing, validation, cancellation, each sort field and ties.
  - [ ] feat(frontend): let editors add appointments — Give each displayed row a frontend-only stable UI key independent of its array index. Derive existing rows' keys from their database IDs; generate a unique key once for each new row and keep it unchanged after saving, even when the server assigns an ID. Save or cancel the new row independently; reject double bookings in demo mode, include the row in sorting and test its ordering and ties.
  - [ ] feat(frontend): let editors remove appointments — Delete one row at a time with confirmation; cancelling leaves it unchanged. Remove unsaved new rows locally without an API request.
  - [ ] feat: support authenticated appointment requests from the frontend — Configure Axios for Django session authentication and CSRF, and provide real editor permission information. Keep any earlier role switch development-only.
  - [ ] chore(backend): make local API testing repeatable with fictional appointments — Add a small Django-format seed fixture and document explicit loading into a disposable development database. Never seed automatically at application startup or load it into production. Verify the seeded data and API permissions with local viewer/editor accounts.
  - [ ] feat(frontend): show the server-backed consultation schedule — Load appointments from the API in normal mode, with explicit loading, empty and failure states. Retain fixtures for tests and the explicit development-only fixture mode. Keep real consultation data in memory only; use `Cache-Control: no-store` for sensitive API responses and do not deliberately persist consultation data in browser storage, service-worker caches or logs.
  - [ ] feat(backend): prevent consultant double bookings — Reject creating or updating an appointment when another row has the same consultant, date and start time; different consultants may use the same time. Enforce the rule in the database so concurrent requests cannot bypass it, and return a clear API error. Decide how consultant names are matched, including case differences, before implementing the constraint; handle existing duplicates before applying it. Test creation, updates, unchanged rows, different consultants and concurrent requests.
  - [ ] feat(backend): prevent concurrent changes from overwriting an appointment — Return a server-managed revision with each saved row and require its expected revision when updating or deleting it. Check the revision and apply the write atomically, including concurrent requests from the same account; advance it on every row change. Reject stale writes without changing data and test conflicts and permissions.
  - [ ] feat(frontend): persist individual appointment changes — Save additions, updates and deletions separately through the API, using returned database IDs and row revisions. Retain unsaved values on validation, double-booking, network or conflict errors and show an actionable error; show the current server version and require review before retrying a stale change. Do not report a failed operation as successful or automatically replay an ambiguous creation.
  - [ ] feat(frontend): show the last loaded schedule when the network fails — If a schedule was loaded in the current authenticated page session, keep it in memory as read-only data with a stale or offline indicator and Retry; disable editing until fresh server data is loaded. If no schedule has been loaded, show an explicit loading failure rather than an empty schedule. Clear sensitive data on logout or an authenticated-session change; do not show it after authentication or authorization failures. Test failure before and after a successful load, stale indicators, retry and editing restrictions.
  - [ ] feat(frontend): refresh tables after server changes — Poll the list API every 10 seconds on already-open screens, scheduling the next request only after the previous one finishes. Pause polling on network failure, show a stale or offline indicator and offer Retry; resume polling after a successful retry. Stop polling on authentication or authorization failure without showing stale data. Pause polling while the tab is hidden and refresh when it becomes visible again, unless polling is paused after a failure. Do not poll in demo mode. Refresh saved rows without overwriting unsaved row values; flag changed or deleted rows and require review before saving stale changes. Test scheduling, failure and retry, visibility changes and preservation of unsaved values.
  - [ ] docs(frontend): explain how to run and verify the appointment workflow — Document local setup, fixture mode versus normal API mode, explicit Django seed loading and reseeding precautions, per-row saves and conflict handling. Explain that fixture-mode saves are in memory and that real persistence and network-failure checks require API mode. Use local viewer/editor accounts to check authentication, permissions, saving, frontend sorting, reload persistence of server-saved rows and the in-memory stale-data fallback.

  Add focused tests alongside each behavioral commit, including network failures before and after loading and authenticated-session changes. Keep Django as the source of truth; the frontend initially keeps real consultation data only in memory. Each row operation succeeds or fails independently. Unsaved row changes are kept in memory and are lost on reload or tab close. Saved changes are immediately available through the API; polling makes already-open screens update shortly afterward.

  Stale viewing is supported only while the current page has already authenticated online and loaded the schedule, but subsequent schedule requests fail due to network problems. Do not show stale data after authentication or authorization failures. Reloading clears the in-memory schedule; if the network is unavailable, show a failure until reconnection rather than promising offline startup.

- [ ] Containerize the apps for staging. Move the Django Dockerfile into `backend/`, add a Vue Dockerfile in `frontend/`, and serve both apps behind one staging URL.
- [ ] After backend and frontend checks pass on the default branch, build and publish both images with a `staging` tag and a commit SHA tag.
- [ ] Deploy the images to staging manually and smoke-test login, viewer access, editor writes and conflict handling. Use staging-only secrets, separate storage, and fictional appointments.

#### Phase 2.2: Future live updates

- [ ] Consider replacing polling with a socket connection that notifies clients of saved row changes. Preserve unsaved row values and conflict checks when updates arrive.

### Phase 3: Production deployment

- [ ] Publish versioned backend and frontend images for each production release.
- [ ] Verify database backup and restore procedures before production use, and back up before applying migrations. Validate migrations against a restored copy and document recovery or rollback steps.
- [ ] Document how to configure, run and update the production deployment.

### Phase 4: SSO and future improvements

- [ ] Add SSO authentication and map authorized editors to the `editor` group. Other users who can sign in remain read-only viewers.
- [ ] Optionally consider a sessionStorage cache only after a privacy decision. If adopted, store only approved fields with a fetch timestamp, expiry and versioned schema; bind the cache to the authenticated session using a non-secret marker, and clear or reject it on logout or session changes. Reject expired, invalid or incompatible entries, surface storage failures, and test reloads, expiry and session changes. Tab duplication or browser session restoration can retain or copy storage, and expiry cannot guarantee immediate erasure. Never use cached data after authentication or authorization failures, or before authentication is established online.
- [ ] Optionally add an admin role for changing the table structure in the frontend.
