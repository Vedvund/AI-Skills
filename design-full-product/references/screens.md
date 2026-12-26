# Designing the screens

Contents: [Frame sizes](#frame-sizes) · [Naming](#naming) · [Module rules](#module-rules) ·
[Claude canvas](#claude-design-canvas) · [HTML output](#html-output) ·
[iOS and Android](#ios-and-android) · [Module review](#module-review)

## Frame sizes

If the user or project names sizes, use those.

| Target | Design at | Must also hold at |
|---|---|---|
| Web desktop | 1440 | 1280 and 1920 |
| Web tablet, key screens | 768 | 1024 |
| Mobile web, key screens | 390 | 320 and 360 |
| Mobile app, shared or iOS | 402×874 (the current iPhone size) | 390 |
| Android, only where it differs | 412 wide | 360 |

Key screens are defined in `inventory.md`. Emails are designed 600 wide and must hold at 390.
Push messages are drawn as the system notification.
Tablets and foldables are in scope only if the project says so.

## Naming

Frame title: `ID / Platform / Module / Screen / State`, for example
`ORD-01 / Web / Orders / Order list / EMP-1`.

File names can't contain spaces or slashes, so use `ORD-01-web-emp-1`.

## Module rules

Repeat these in full for each module, and in every brief to a subagent. "Same as
before" gets ignored.

1. The exact token names and values, and where the approved components are.
2. The screens and states in this module, copied from `inventory.json`.
3. The frame sizes and platform rules.
4. The product's own terms.
5. Out of scope: anything not listed. Don't touch other modules' frames.

Lay each flow out left to right, one row per flow, with a title above the row. Put
reasoning in notes beside a frame, never inside the screen.

Order within a module: default states first, then the other states. Keep navigation,
headers, and the position of repeated elements identical across screens.

## Claude Design canvas

The standalone claude.ai/design site closed on 14 December 2026. Designs are now
canvases made inside Claude, so ignore older guides.

- **Ask for it by name:** "one design canvas with these named pages". Otherwise you may
  get a pile of loose HTML files. In Claude Code use `/design`.
- **Check that it works first.** After Gate 1, create the canvas with its seven pages
  and two linked test frames. Confirm that both open and that the link works in Play,
  which some users have reported broken. If it is broken, tell the user and build the
  prototype as one interactive frame or as HTML. Delete the test frames.
- Let the canvas's own instructions control the file format. It can change.
- **Limits seen in December 2026:** 40 pages, 512 files and 256 MB per canvas, with one
  file per frame. Count before you start: 60 screens × 2 platforms × 4 states is
  already 480. Very full canvases may also load slowly. Above about 400 frames, group
  small states into one frame, or use one canvas for web and one for mobile. Splitting
  breaks "everything in one project", so ask the user first.
- For a big module, use pages such as `03 Web App: Orders`. Keep the section number.
- There is no version history. Duplicate the canvas before any large change.
- Keep explorations on their own page and delete them after the choice is made.
- Comments sometimes go missing or attach to the wrong element. Ask for feedback with
  the frame ID, in chat if needed.
- Designing uses the same allowance as chat and Claude Code. Small fixes cost less as
  direct edits or comments than as new chat requests.

**Recording frames:** put the exact frame title in `inventory.json`. If one frame shows
several states, list them all in its title, such as
`ORD-01 / Web / Orders / Order list / LOD + ERR`, and use that title for each state.

## HTML output

```
design/
  index.html              gallery: every frame, grouped by section
  tokens.css              design tokens as CSS variables
  flows.html              01 User Flows
  design-system.html      02 Design System
  prototype.html          05 Prototype: a start link for each flow
  components.css          components, using only tokens
  states.js               shows one state at a time
  screens/web/ORD-01-order-list.html
  screens/mobile/ORD-01-order-list.html
```

- Start from `assets/starter/` in this skill: copy `states.js` to `design/` and base each
  screen on `screen.html`. Set font sizes in `rem` so the 200% text check works.
- One file per screen and platform, holding all its states. Choose the state from the
  URL: `ORD-01-order-list.html?state=EMP-1`.
- Mark each state's container with `data-state="EMP-1"`. The check script looks for it.
- Web screens are responsive, so `web`, `web-768` and `web-390` can share a file. Check
  the page at each width before recording it.
- Link screens with ordinary `<a href>` links, so the screens are also the prototype.
- No build step, CDN or local `fetch`: every page must open with a double-click.
- Use real buttons, links, labels and headings. Style only through tokens.
- `index.html` shows each frame's title, and links to each state.

**Recording frames:** put the path relative to `design/` in `inventory.json`, such as
`screens/web/ORD-01-order-list.html`. Adding `?state=EMP-1` is optional. The script can't
tell whether a shared file works at 768 and 390, so look at each width yourself.

If you have a browser tool, open each state and look at it. Some browser tools block
`file://`; serve `design/` on localhost, then stop the server. Keep screenshots in
`design/screenshots/`. If not, tell the user the
screens are not visually checked.

## iOS and Android

Design a shared mobile frame. Add separate `ios` and `android` frames only where they
differ. Keep the content, terms, colour roles, spacing and features the same.

| Area | iOS | Android |
|---|---|---|
| Main navigation | floating tab bar, up to 5 | full-width bar, 3–5, pill behind the active icon |
| Back | back button at top left, edge swipe | system back; up arrow in the app bar |
| Main create action | toolbar button | floating action button where it fits |
| Text | Dynamic Type styles, body 17 pt | type roles, body 16 sp |
| Touch feedback | highlight | ripple |
| Dialogs, pickers, share, permissions | system versions | system versions |
| Touch target | 44×44 pt | 48×48 dp |
| Icons | SF Symbols | Material Symbols |

- Without clear rules, mobile designs drift towards web habits. No hover states, no
  tiny targets, nothing under the status bar or home indicator (about 62 pt at the top
  and 34 pt at the bottom on current iPhones).
- Use bottom sheets where the web version uses a dialog.
- On iOS, keep the glass material on navigation and controls, off the content. In a
  static design, label it "system material" and don't invent blur values.
- Show one key screen per module at 200% text size.
- The output is a design, not native code.

## Module review

Look at the rendered frames and check:

- [ ] Every screen and state in the inventory for this module exists
- [ ] Only design system components and tokens are used
- [ ] No overlap, clipped text or misalignment, including with the longest real text
- [ ] Contrast and target sizes meet the rules
- [ ] Every button leads to a screen in the inventory, or is marked as designed later
- [ ] Errors say what happened and what to do; empty states offer a next step
- [ ] Content is realistic, consistent between screens, and not invented as fact
- [ ] It matches the previous module side by side
- [ ] Nothing was added that isn't in the inventory
