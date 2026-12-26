# Reading the project and building the inventory

Contents: [Find screens](#find-screens) · [Find everything else](#find-everything-else) ·
[Cross-checks](#cross-checks) · [Partial projects](#partial-projects) ·
[States](#states) · [Often-missed screens](#often-missed-screens) ·
[Store and legal rules](#store-and-legal-rules) · [File format](#inventoryjson) ·
[Flows](#flowsmd) · [Avoiding invented features](#avoiding-invented-features)

## Find screens

1. Detect every app and stack from the manifests (`package.json`, `pubspec.yaml`,
   `build.gradle*`, `*.xcodeproj`, `composer.json`, `Gemfile`, `pyproject.toml`,
   `requirements.txt`). A monorepo can hold several apps; repeat for each.
2. Read the routes. Exclude dependencies, build output and tests.
3. Search separately for overlays and form steps. They usually have no route, so a
   route list alone always under-counts.
4. Read the navigation config. A menu item with no route, or a route nothing links
   to, is a finding.
5. Read the guards. Note the role, and what a refused user sees.
6. Check indirect sources: translation files, email templates, deep links, analytics
   event names, feature flags, end-to-end tests and stories.

These patterns are starting points. Also find the project's own modal or sheet
wrapper and search for its name.

| Stack | Routes | Overlays | Guards |
|---|---|---|---|
| Next.js | `app/**/page.*`, plus `loading`, `error`, `not-found`; or `pages/**` except `_*` and `api/`. Ignore `(group)` in the URL and skip `_folder` | folders starting `@` or `(.)` can be modals; also the React row | `proxy.*`, `middleware.*`, `redirect(` |
| React Router | `app/routes.ts`, `<Route`, `createBrowserRouter`, `useRoutes(` | `<Modal`, `<Dialog`, `<Drawer`, `<Sheet`, `<BottomSheet`, `<Popover` | `hasPermission`, `role ===` |
| Vue, Nuxt | `createRouter`, `routes:`, `pages/**/*.vue` | `<v-dialog`, `<el-dialog`, `<Dialog`, `<Teleport` | `beforeEach`, `beforeEnter`, `meta:`, `definePageMeta` |
| Angular | `path:`, `loadComponent`, `loadChildren` | `MatDialog`, `MatBottomSheet` | `canActivate`, `canMatch`, `canDeactivate` |
| SvelteKit | `+page.svelte`, `+error.svelte` | `<dialog`, `Modal` | `hooks.server.*`, `redirect(` |
| Django | `urlpatterns`, `include(`, `admin.site.register`. `include("django.contrib.auth.urls")` alone adds 8 URLs | templates with `modal`, `<dialog` | `login_required`, `permission_required`, `*Mixin` |
| Rails | `config/routes.rb`. `resources` makes 7 routes; only index, show, new and edit are pages | `turbo_frame_tag`, `modal` | `before_action`, `authorize`, `can :` |
| Laravel | `routes/*.php` | `<x-modal`, Livewire | `middleware(`, `Gate::define`, `app/Policies`, `@can` |
| Flutter | `GoRoute(`, `ShellRoute(`, `MaterialPageRoute` | `showModalBottomSheet`, `showDialog` | `redirect:` |
| Expo, React Native | `app/**/*.tsx` except `_layout`; `Stack.Screen`, `Tab.Screen` | `presentation: 'modal'` or `'formSheet'`, `BottomSheet`, `Alert.alert` | `Protected guard`, `isSignedIn` (read both branches) |
| SwiftUI | `NavigationStack`, `navigationDestination(`, `NavigationLink`, `TabView` | `.sheet(`, `.fullScreenCover(`, `.popover(`, `.alert(`, `.confirmationDialog(` | auth checks in the root view |
| Compose | `NavHost`, `composable(`, `NavDisplay`, `entry<` | `ModalBottomSheet`, `AlertDialog(` | `startDestination`, auth `when` |

Form steps in any stack: `step`, `currentStep`, `wizard`, `Stepper`.

Framework route listers (`bin/rails routes`, `php artisan route:list`) run project
code, so ask first. Static reading is enough.

**Reconcile the count.** Routes found = screens + exclusions, each with a reason.

## Find everything else

| What | Where |
|---|---|
| Endpoints | `openapi.*`, `swagger.*`, `*.graphql` (each mutation needs a trigger in the UI), route handlers, controllers |
| Models | `schema.prisma`, `models.py`, `db/schema.rb`, `app/Models`, SQL migrations |
| **Status enums** | On the models. Each value is usually a state of the detail screen, and each change of status needs someone to trigger it. This is the richest hidden source |
| Roles | enums named Role, Permission or Scope; seeds; policies; `CREATE POLICY`; admin-only routes |
| Notifications | mailers, templates, push, SMS, scheduled jobs |
| Handled states | `isLoading`, `isError`, `Skeleton`, `onError`, API error codes. Each distinct error code needs a message |
| Branding | theme files, CSS variables, Tailwind config, `assets/`, logo, app icon |

## Cross-checks

An empty cell is a question for the user, not automatically a missing screen.

Write the results of checks 2 and 4 as tables in `flows.md`. One flow per role is
enough to pass the script, so these tables are what catch things like a role with no way
to log out.

1. **Endpoints.** Give every endpoint one result: a screen ID, or an exclusion such as
   "system: webhook", or a gap.
2. **Models.** For each model ask who can list, view, create, edit and delete it, and
   on which screen. Valid answers: a screen ID, "system only", "not needed because…",
   or a gap.
3. **Role actions.** Add the other verbs: approve, assign, export, invite, archive,
   refund. For each role: allowed, own items only, or denied. If denied, is the
   control hidden, disabled with a reason, or is there a no-permission screen?
4. **Role journeys.** Walk every role through: first open → sign up or invited →
   verify → onboard → main task → get notified → return → change settings → recover
   from a failure → get help → log out → delete account. Include signed-out, invited
   but not accepted, suspended, and admin.
5. **Notifications.** Each one needs a trigger, a recipient, a channel, and a landing
   screen, plus what happens if the item was deleted or the user is signed out.

## Partial projects

- **Docs only:** nouns become objects, verbs become actions. Build the cross-checks
  from them. The source is the document and section. Contradictions become questions.
- **Backend only:** every screen comes from an endpoint or model, so mark it
  `Derived`. Don't assume every endpoint has a screen.
- **Frontend only:** use the API client calls and mocks as the endpoint list.
- **Very little of anything:** say so. Ask for a short description of users and main
  tasks before you list screens.

## States

| Code | Meaning | Code | Meaning |
|---|---|---|---|
| `DEF` | default, with data | `DIS` | disabled |
| `EMP-1` | empty, first use | `NOP` | no permission for this role |
| `EMP-0` | empty, user cleared it | `DNY` | device permission denied |
| `EMP-S` | no search results | `OFF` | offline |
| `PAR` | partial or stale data | `NTF` | not found or deleted |
| `LOD` | loading | `LCK` | locked by plan or quota |
| `LOM` | loading more, refreshing | `EXP` | session or link expired |
| `SUB` | submitting | `CNF` | confirm a destructive action |
| `ERR` | system error, with retry | `VAL` | validation errors |
| `SUC` | success | `ST-<name>` | a status or API error from the project, such as `ST-REFUNDED` or `ST-SLOT-FULL` |

Each screen has a `kind`. The check script expects these states for it. If one
doesn't apply, put it in `skipped_states` with the reason.

| Kind | Expected states | Also consider |
|---|---|---|
| `list` | DEF, EMP-1, LOD, ERR | EMP-S if searchable, LOM if paged, OFF |
| `detail` | DEF, LOD, ERR, NTF | NOP, one `ST-` per status |
| `form` | DEF, VAL, SUB, ERR, SUC | DIS, unsaved-changes prompt |
| `dashboard` | DEF, EMP-1, LOD, ERR | PAR when one widget fails |
| `search` | DEF, EMP-S, LOD, ERR | before typing |
| `payment` | DEF, VAL, SUB, ERR, SUC | declined, pending, cancelled |
| `otp` | DEF, VAL, SUB, ERR, EXP, SUC | resend countdown, too many attempts |
| `upload` | DEF, SUB, VAL, ERR, SUC | |
| `permission` | DEF, DNY | |
| `confirm` | DEF, SUB, ERR | |
| `static` | DEF | |
| `message` | DEF | emails and push; one `ST-` per variant |

- **Default and status:** `DEF` shows the most common status. Put that status in
  `skipped_states` as "shown as DEF", and give each other status its own `ST-` state.
- **Two versions of one state:** add a name after a dot, such as `ERR.load` and
  `ERR.save`. Either one satisfies `ERR`. Use this for an action inside a list (`SUB.row`)
  or a message after an action (`DEF.cancelled`).
- **Success that moves on:** if a form goes straight to another screen, skip `SUC` with
  "moves to <ID>".
- **Key screens** also get `web-768` and `web-390` frames, default state only. They are
  the screens in the main flows, plus any with a table or complex layout.

**State or separate screen?** Give it its own row if it has its own route, purpose
or data entry. Otherwise it is a state.

## Often-missed screens

Include one only if its trigger exists in the project.

| Area | Screens | Trigger |
|---|---|---|
| Auth | check your email, expired link, reset success, account locked, SSO error, session expired, verify new email or phone | sign-in exists |
| Invites | send, accept (new and existing user), expired, revoke | invite or member model |
| Account | change password, linked logins, devices, export data, delete account | accounts exist |
| Billing | plans, checkout, declined, pending, receipt, cancel, past due, quota reached | payment model |
| Notifications | inbox, preferences, unsubscribe page | notification code |
| Admin | user list and detail, change role, suspend, audit log, moderation queue | admin role; user reports need someone to receive them |
| Web system | 404, 403, 500, maintenance, offline, cookie consent | any web app; consent depends on tracking and region |
| Mobile system | splash, forced update, offline, permission request and denied, deep link target missing | mobile app |
| Bulk data | import mapping, import errors, export ready, bulk confirm | import or export endpoints |
| Outside the app | emails, push text, PDF or print, public share page | templates or share tokens |

## Store and legal rules

Checked December 2026. Mark these `Required` and cite the rule. They still need the
user's approval at Gate 1. Rules change, so tell the user to re-read the
[Apple guidelines](https://developer.apple.com/app-store/review/guidelines/) and
Google Play policies before submitting. This is not legal advice.

| If the mobile app has | It needs | Rule |
|---|---|---|
| Account creation | Account deletion inside the app (deactivating is not enough) | Apple 5.1.1(v), [Google Play](https://support.google.com/googleplay/android-developer/answer/13327111) |
| Account creation, on Google Play | Also a **web** page to request deletion, even for a mobile-only product | Google Play, same page |
| Anything at all | Privacy policy link in the app | Apple 5.1.1(i), Google Play User Data |
| Content posted by users | Filter, report, block, contact details | Apple 1.2, Google Play UGC |
| AI-generated content | A way to report it inside the app | Google Play AI content |
| Personal data shared with third parties, including AI | Disclosure and explicit permission | Apple 5.1.2(i) |
| Third-party login for the main account | An equivalent privacy-focused login option (exceptions apply) | Apple 4.8 |
| Restorable purchases | Restore purchases | Apple 3.1.1 |
| Subscriptions | Price, billing period, renewal terms and a clear way to dismiss | Apple 3.1.2, Google Play |

Asking for device permissions differs by platform. On iOS, a screen shown before the
system prompt has one button such as "Continue", with no cancel. On Android, always
offer "No thanks". On both, ask when the feature is used, not at launch.

## inventory.json

```json
{
  "product": "Example Shop",
  "output": "canvas",
  "canvas_url": "",
  "approvals": { "inventory": "", "direction": "", "system": "" },
  "roles": ["buyer", "admin"],
  "sources": [
    { "id": "route:/orders", "kind": "route", "where": "app/orders/page.tsx:1", "screens": ["ORD-01"] },
    { "id": "POST /orders/{id}/cancel", "kind": "endpoint", "where": "api/orders.py:88", "screens": ["ORD-03"] },
    { "id": "POST /webhooks/pay", "kind": "endpoint", "where": "api/hooks.py:12", "screens": [], "excluded": "system: webhook" }
  ],
  "screens": [
    {
      "id": "ORD-01",
      "name": "Order list",
      "type": "page",
      "kind": "list",
      "module": "Orders",
      "purpose": "Find an order and see its status",
      "roles": ["buyer", "admin"],
      "basis": "Found",
      "source": "app/orders/page.tsx:1",
      "status": "listed",
      "frames": {
        "web":     { "DEF": null, "EMP-1": null, "EMP-S": null, "LOD": null, "ERR": null },
        "web-768": { "DEF": null },
        "web-390": { "DEF": null },
        "mobile":  { "DEF": null, "EMP-1": null, "EMP-S": null, "LOD": null, "ERR": null }
      },
      "skipped_states": {},
      "proposed": []
    }
  ],
  "flows": [
    { "id": "F-01", "name": "Cancel an order", "roles": ["buyer"], "steps": ["ORD-01", "ORD-02", "ORD-03"] }
  ],
  "gaps": [
    { "id": "G-01", "question": "Admins can create refunds in the API but no screen does it. Design one?", "suggestion": "Yes, on order detail", "answer": "" }
  ]
}
```

- **id:** module code and number. Never renumber or reuse one. The same screen on web
  and mobile keeps one ID with two platforms.
- **type:** page, tab, modal, drawer, sheet, step, system, email.
- **basis:** `Found` (in code or docs), `Derived` (an endpoint, model or role needs
  it), `Required` (cite the rule), `Proposed` (common practice only). If you list a
  `Derived` screen but aren't sure it is wanted, also add a gap that asks.
- **proposed:** states, fields or actions on this screen that no source mentions, such as
  `["EXP state", "guest name field"]`. Show them at Gate 1; they need approval too.
- **gap:** a source with no screen yet points to its question: `"gap": "G-01"`.
- **where** and **source:** a path relative to the project root, with a line number or
  `#section`. Use `rule: …` for a published rule and `user: …` for something the user
  said. The script checks that the file and line exist. For a `Proposed` screen, use
  `proposed: <reason>`.
- **status:** `listed` → `approved`. Or `excluded` / `future`, with a `reason`.
- **frames:** platform → state → `null` until it is designed, then the frame's
  reference (see `screens.md`). Platforms: `web`, `web-768`, `web-390`, `mobile`,
  `ios`, `android`, `email`, `push`. Use `ios` and `android` only for frames that differ from `mobile`.
- **Exclusions:** redirects, API handlers and layouts stay in `sources` with an
  `excluded` reason, so the count reconciles.
- **flows:** add `"status": "future"` to a flow that needs a screen planned for later.
- A screen that belongs in no flow, such as a 404, needs `"no_flow": "<reason>"`.

## flows.md

First the role journey and model tables, then one entry per flow: ID, role, goal, trigger, what must be true first, and where it
ends. Use screen IDs for every step, and include at least one failure path and the
way back. Mermaid works:

```mermaid
flowchart LR
  A[ORD-01 Order list] -->|tap order| B[ORD-02 Detail]
  B -->|Cancel| C[ORD-03 Confirm]
  C --> D{Already shipped?}
  D -->|no| E[ORD-02 / ST-CANCELLED]
  D -->|yes| F[ORD-03 / ERR]
```

## Avoiding invented features

- Commented-out code, disabled flags, unused components and unused dependencies are
  not proof of a live feature. List them as questions.
- When code and docs disagree, record both and ask. Mark roadmap items `future`.
- If the source doesn't say, prefer a state or modal over a new page.
- After Gate 1 the list is frozen. Record later additions in `progress.md` with the
  reason, and ask before designing them.
- Code search can't see screens built by a CMS or server. If the project has one, ask.
- Say "complete against the sources I read", and list them.
