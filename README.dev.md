# consultationlist development

See the [project README](./README.md) for the concept and editing workflow.

## Technology stack

- **Frontend:** Vue 3 with TypeScript and plain CSS.
- **Row reordering:** SortableJS via VueDraggablePlus.
- **Date picker:** Native HTML `<input type="date">`.
- **Backend:** Django REST Framework (DRF).
- **Live updates:** A socket connection (e.g. WebSocket) between the devices and the server to track user activity live.
- **Deployment:** Docker containers, with a new image for each release.

## Maintainability

Keep the test suite small and give new contributors a short guide.

- **Backend tests (pytest):** Editors can change rows, but viewers cannot write through the API. When two sessions on the same account request the edit lock at the same time, only one succeeds and only that session can save. Viewers see only published rows until editing ends, then see the saved changes, including row order. Use a controlled clock to test that 30 seconds of inactivity releases the lock, publishes saved drafts and prevents the old session from saving.
- **Frontend test (Vitest):** When another session holds the lock, show the lock message and disable the Edit button. Start with manual browser checks for drag-and-drop and the native date picker.
- **JSON fixtures:** Share one small, deterministic API-shaped frontend dataset between Vitest and local fixture mode. Use fixed IDs, dates and times, several rows for reordering, equal date/time values and populated and empty optional fields. Keep the shared dataset valid and clone it before each test or store initialization; construct invalid cases in individual tests. Use a separate Django-format seed fixture for local API testing, without adding a conversion framework. Keep pytest independent using the existing appointment factory. Never use real consultation records.
- **CI:** Run pytest, Vitest and `vue-tsc --noEmit`. Add regression tests when bugs reveal gaps rather than aiming for exhaustive coverage.
- **Contributor guide:** Explain how to load the JSON fixtures, run the app and tests locally, understand locking and publishing, and add an appointment field from Django through to Vue.

## Implementation plan

### Phase 1: Foundation

- [x] Decide on the [technology stack](#technology-stack).
- [x] Set up the repository structure, local development environment and basic CI.
- [x] Define the hardcoded table structure and the data model.
- [x] Build the backend API for listing, adding, editing, deleting and reordering rows.
  - [x] test: catch regressions in appointment API creation
  - [x] feat(consultations): preserve user-defined appointment order
  - [x] feat(consultations): enable appointment reordering via API
- [x] Add role handling for local accounts without SSO. Only members of the `editor` group can edit; other authenticated users are read-only viewers and need no separate group.
  - [x] feat(consultations): restrict appointment writes to editors

### Phase 2: Frontend and live editing

#### Phase 2.1: Frontend and staging

- [ ] Build the read-only table for viewers and the editable table for editors, including row sorting. Use the existing API and add an Edit button; for now, saves are immediately visible to viewers.
  - [ ] chore(frontend): establish a runnable foundation for the appointment UI — Set up Vue 3, TypeScript, Pinia, plain CSS and Vitest.
  - [ ] ci(frontend): catch frontend regressions from the first increment — Add Vitest and `vue-tsc --noEmit` to CI as soon as the frontend foundation exists.
  - [ ] feat(appointments): centralize saved rows for a consistent table state — Define appointment types and a store populated with fictional JSON fixtures, without API calls.
  - [ ] chore(frontend): make fictional appointments reusable for local UI testing — Share the deterministic frontend JSON dataset with Vitest and add explicit development-only fixture mode, enabled with `VITE_USE_FIXTURES=true npm run dev`. Initialize Pinia from a clone, show a "Demo data — saves are in memory" banner and provide a development-only viewer/editor switch. Bypass real API calls in this mode; never silently substitute fixtures after an API failure. Keep fixture mode out of production and its data separate from the real-account localStorage cache.
  - [ ] feat(appointments): let viewers read the consultation schedule — Render the fixed columns in an accessible read-only table, including an empty state.
  - [ ] feat(appointments): isolate edits so cancel preserves saved appointments — Add an editor-only Edit button, copied draft rows, editable fields and Cancel. Verify that typing does not mutate saved rows.
  - [ ] feat(appointments): let editors prepare new appointments before saving — Add draft rows with stable temporary keys independent of their array index.
  - [ ] feat(appointments): let editors remove appointments without losing cancellation — Remove rows from the local draft only; Cancel restores saved rows and discards unsaved additions.
  - [ ] feat(appointments): make completed drafts visible in the saved table — Validate and save field changes, additions and deletions together in memory. Keep invalid drafts open.
  - [ ] feat(appointments): let editors arrange appointments by dragging — Use VueDraggablePlus to change draft order only. Save preserves the order; Cancel discards it.
  - [ ] feat(appointments): make row reordering available without dragging — Add Up and Down buttons using the same draft array, with first-row and last-row boundary guards.
  - [ ] feat(appointments): warn before saving a non-chronological schedule — Allow custom row order, but compare appointment date and time together before saving. If the draft is not chronological, ask "This order is not chronological. Save anyway?" before any save requests or in-memory commit. Equal date/time values may appear in either order without a warning. Moving rows never changes their date or time, and neither saving nor viewer rendering automatically sorts them. Viewers see the saved custom order. Test chronological and equal-time rows, date/time inversions, confirmation and cancellation without writes.
  - [ ] refactor(appointments): unify edit controls around one save lifecycle — Consolidate permission, editing and saving state. Disable inputs, dragging and conflicting actions while saving, prevent duplicate submissions and exercise an asynchronous test save.
  - [ ] feat(api): support authenticated appointment requests from the frontend — Configure Axios for Django session authentication and CSRF, and provide real editor permission information. Keep any earlier role switch development-only.
  - [ ] chore(consultations): make local API testing repeatable with fictional appointments — Add a small Django-format seed fixture and document explicit loading into a disposable development database. Never seed automatically at application startup or load it into production. Use normal API mode with local viewer/editor accounts to check authentication, permissions, saving, reordering, reload persistence and network-failure cache fallback.
  - [ ] feat(appointments): show the server-backed consultation schedule — Replace fixture initialization with API loading and explicit loading, empty and failure states. Keep fixtures for tests.
  - [ ] feat(appointments): retain the last loaded schedule across reloads — Write and read the last successfully fetched schedule in localStorage with its fetch timestamp. Include authenticated-account isolation, cache expiry and a versioned schema; reject invalid or incompatible entries and clear the cache on logout or account changes. Document which consultation fields may be stored locally, and surface storage failures without blocking online use. Test persistence and safeguards together. Do not persist drafts or queue saves in this phase.
  - [ ] feat(appointments): show cached appointments when the network fails — Use the persisted cache for a read-only fallback with an offline or stale indicator and Retry; disable editing until fresh server data is loaded. If no valid cache exists, show an explicit loading failure rather than an empty schedule. Enforce the authentication limits below and never fall back after authentication or authorization failures. Test fallback, stale indicators and editing restrictions separately from storage persistence.
  - [ ] feat(appointments): preserve appointment changes across reloads — Persist additions and edits using the existing API, use returned database IDs, retain drafts on failure and refresh saved rows after success.
  - [ ] feat(appointments): persist removals without misreporting save success — Delete removed saved rows through the existing API before submitting the remaining row order. Do not send deletes for unsaved additions; retain the remaining draft and report partial failures explicitly.
  - [ ] feat(appointments): preserve editor-defined order across reloads — Persist ordering after new rows receive database IDs, sending the complete saved-ID sequence to the order endpoint.
  - [ ] feat(appointments): refresh viewer tables after server changes — Use polling for already-open viewer screens in this phase. Refresh saved state without overwriting active local drafts; flag newer server data during editing and require review before saving a stale draft. Defer locks, delayed publishing and sockets to Phase 2.2.
  - [ ] docs(frontend): explain how to run and verify the appointment workflow — Document local setup, fixture mode versus normal API mode, explicit Django seed loading and reseeding precautions, checks and the temporary immediate-visibility behavior. Explain that fixture-mode saves are in memory and that real persistence and network-failure checks require API mode.

  Add focused tests alongside each behavioral commit, including cached viewing after a failed reload, missing or invalid caches and account isolation. Keep Django as the source of truth; localStorage holds only a potentially stale read-only cache in this phase. The existing API saves individual rows and ordering separately, so handle partial failures explicitly and do not report complete success if ordering fails. Saved changes are immediately available through the API; polling makes already-open viewer screens update shortly afterward.

  Cached viewing is supported when the application can load and the current account has been authenticated online in that application session, but subsequent schedule requests fail due to network problems. Do not fall back to cached data after authentication or authorization failures. If authentication cannot be established after a reload, require reconnection before displaying consultation data. Full offline startup is not promised: localStorage does not cache application assets, and service-worker asset caching is a separate future decision.

- [ ] Containerize the apps for staging. Move the Django Dockerfile into `backend/`, add a Vue Dockerfile in `frontend/`, and serve both apps behind one staging URL.
- [ ] After backend and frontend checks pass on the default branch, build and publish both images with a `staging` tag and a commit SHA tag.
- [ ] Deploy the images to staging manually and smoke-test login, viewer access, and editor writes. Use staging-only secrets, separate storage, and fictional appointments. Allow only one active editor until the lock is implemented.

#### Phase 2.2: Session locking and live editing

- [ ] Implement the backend edit lock for the appointment list. The lock belongs to the Django session that acquired it, not the user account. Only that session can write, reorder, or release the lock, even when another device is signed in with the same account.
  - [ ] feat(consultations): reserve the edit lock for one session at a time — Store the lock in the database so only one session can acquire it.
  - [ ] feat(consultations): restrict appointment writes to the lock holder — Add endpoints to acquire and release the lock. Only the session holding it can add, edit, delete, or reorder appointments.
  - [ ] feat(consultations): expire inactive locks without waiting for another request — Renew the lock on explicit editor activity such as typing, adding, deleting, reordering or saving, using throttled activity notifications while online. Polling, socket traffic and idle heartbeats must not renew it. Add a backend expiry worker with a documented scheduling tolerance to publish saved drafts and release expired locks even when no requests arrive; reject expired-session writes immediately on the write path.
- [ ] Connect the Edit button to the lock API. Enter edit mode only after acquiring the lock. Show a message and disable editing when another session holds it.
- [ ] Keep draft changes, including row order, separate from the published list. Publish saved drafts when editing ends, either on release or after 30 seconds of inactivity. Reject further writes from the old lock holder unless it acquires a new lock.
  - [ ] feat(appointments): make saving and finishing editing distinct actions — In Phase 2.2, Save persists the server draft without publishing and keeps edit mode open. Finish editing publishes only confirmed saved changes and releases the lock; require Save or explicit discard when local unsaved changes remain. Cancel discards local changes since the last successful Save, not earlier server-saved changes. Timeout publishes only successfully saved server changes and retains unsaved local changes for recovery.
- [ ] Recover local edit drafts without overwriting newer server changes.
  - [ ] feat(consultations): reject stale drafts before they overwrite newer changes — Add a server-managed revision for the editable appointment list, including row order. Return the revision with its matching snapshot and require the expected revision on saves. Check the revision and apply writes atomically, advancing the revision for every saved list change. Coordinate draft saves and publishing with this revision rather than versioning only the published view.
  - [ ] feat(consultations): save complete drafts without partial or duplicate writes — Add one atomic draft-save operation covering additions, edits, deletions and order. Validate the active session lock and expected revision in the same transaction. Use an account- and operation-scoped idempotency key with a request fingerprint and stored result so a retry of the same request cannot create duplicate rows; reject key reuse with a different payload and enforce current permissions on retries. Return the saved snapshot and revision, and update the frontend save lifecycle to use this operation.
  - [ ] feat(appointments): preserve unsaved drafts across reloads and disconnections — Store draft fields, additions, deletions, row order, stable UI keys and the base server revision in localStorage, separately from the read-only cache. Apply account isolation, schema validation, expiry and cleanup rules; give each editing tab a stable draft identity so tabs on the same account do not overwrite each other. Label recovered changes as not saved to the server. Clear the corresponding draft only after confirmed save success or explicit discard.
  - [ ] feat(appointments): resume recovered drafts only after checking current server state — On reconnect, refresh authentication and permissions and let the editor explicitly resume. Verify or reacquire the session edit lock if it expired or was released, then compare the draft's base revision with the current editable server revision. Require review or reconciliation when they differ; retain the draft when saving fails. Do not automatically acquire locks or replay queued saves.
  - [ ] test(appointments): protect recovered drafts from stale or duplicate saves — Cover expired locks, changed revisions, permission loss, failed saves, tab isolation and confirmed-success cleanup. After an ambiguous response, retain the original save intent and idempotency key, reconcile with the server and retry only explicitly without duplicating appointments. Test atomic rollback and idempotent retries on the backend; refetching alone is not duplicate protection.
- [ ] Add the socket connection to sync changes live between editors and notify viewers when a new version is published. Enforce the edit lock on the backend, not in the socket UI. Keep viewer API responses, socket notifications and localStorage caches limited to published data; never overwrite active local drafts with incoming updates.
- [ ] Add the tests, JSON fixtures and contributor documentation described under [Maintainability](#maintainability).

### Phase 3: Production deployment

- [ ] Publish versioned backend and frontend images for each production release.
- [ ] Verify database backup and restore procedures before production use, and back up before applying migrations. Validate migrations against a restored copy and document recovery or rollback steps.
- [ ] Document how to configure, run and update the production deployment.

### Phase 4: SSO and future improvements

- [ ] Add SSO authentication and map authorized editors to the `editor` group. Other users who can sign in remain read-only viewers.
- [ ] Optionally add an admin role for changing the table structure in the frontend.
