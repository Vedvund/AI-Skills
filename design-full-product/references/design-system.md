# Design system

Contents: [Existing brand](#existing-brand) · [Two directions](#two-visual-directions) ·
[Foundations](#foundations) · [Accessibility](#accessibility-wcag-22-aa) ·
[Components](#components-and-states) · [Navigation](#navigation) ·
[Token files](#token-files) · [Deliver it](#deliver-it)

## Existing brand

Take values from code and token files, not screenshots; that gives far fewer
off-system colours and components. Look in theme files, CSS variables, Tailwind
config, component source, the logo and the app icon. Keep the brand and fill the
gaps. If a brand colour fails contrast, keep it for large or decorative use, add an
accessible shade for text and controls, and tell the user.

## Two visual directions

Generic output comes from choices nobody made. Take the look from the product's
subject, its users and where they use it.

- Name a specific, established style. "Clean and modern" is not a direction.
- The two must differ on at least four of: colour temperature, type character,
  density, shape, depth, imagery, motion. Two palettes on one layout is one direction.
- Show both on the **same** real screens: one data-heavy web screen and one mobile
  screen, with the same content.
- For each, give: a name; one line tying it to a fact about this project; 4–6 colours
  with measured contrast; fonts and their licence; radius, spacing and depth rules;
  one signature element; one risk. Say which you would pick and why.

Check each before showing it:

- Swap in a competitor's logo. If it still fits, it's too generic.
- Avoid the usual AI defaults unless the brand calls for them: cream background with
  a serif and terracotta; near-black with one acid accent; purple gradient on white;
  identical rounded cards with the same grey shadow; all-caps labels over every heading.
- Does every card, icon and badge carry information?
- Does it survive the longest real text, and an empty account?

Product screens should behave conventionally and be distinctive in type, colour,
density and tone. Use expressive fonts for headings and brand moments, and very
readable or system fonts for dense UI and native apps.

## Foundations

- **Colour:** neutrals, brand, and success / warning / error / info, as roles (text,
  surface, border, action), not as raw shades. Include dark mode only if the project
  has it or the user asks.
- **Type:** a role-based scale. Body is 16 px on web, 17 pt on iOS and 16 sp on
  Android. iOS text is never under 11 pt, Android body never under 12 sp.
- **Spacing:** 4 px base with an 8 px rhythm.
- **Grid:** the project's existing breakpoints if it has any. Otherwise 0, 600, 840,
  1200 and 1600.
- **Radius, border, shadow:** a few steps each, with a rule for when each is used.
- **Icons:** one licensed set at fixed sizes: the project's own, or the chosen library's.
  Don't draw icons or type their paths from memory. If you have no copy of the set, ask
  to download it, or use a labelled placeholder with the icon's name. SF Symbols and SF
  fonts are for Apple platforms only.
- **Fonts:** if you don't have the font file, show the fallback and say so.
- **Motion:** two or three durations and easings, each with a reduced-motion version.
- **Voice:** a short list of the product's own terms, and words never to use.

## Accessibility: WCAG 2.2 AA

| Topic | AA requirement |
|---|---|
| Text contrast | 4.5:1; 3:1 for large text (24 px, or about 18.7 px bold) |
| Controls, input borders, icons, chart parts | 3:1 against what is next to them |
| Colour | never the only signal; add text or an icon |
| Target size | 24×24 px |
| Reflow | works at 320 px wide with no sideways scrolling (data tables exempt) |
| Text size | still works at 200% |
| Focus | always visible, and never fully hidden behind sticky bars |
| Dragging | always has a tap or click alternative |
| Errors | say in text what is wrong and how to fix it |
| Legal, financial or data changes | can be undone, checked or confirmed |
| Sign-in and codes | allow paste, autofill and password managers |
| Repeated entry | don't ask twice for the same data in one process |

House rules that go further (these are AAA or platform rules, so don't call them AA):
touch targets of 44×44 pt on iOS and 48×48 dp on Android, and a focus ring at least
2 px thick with 3:1 contrast. A control 48 px high satisfies both platforms.

Disabled controls are exempt from contrast, but keep them readable. Never round a
ratio up to a pass: 4.48 fails.

## Components and states

Specify a small set completely instead of a large one partly. Build only what the
inventory needs. Every interactive component has default, hover (web only), focus,
pressed and disabled, plus:

| Component | Also needs |
|---|---|
| Button, icon button | primary, secondary, tertiary, destructive; sizes; loading |
| Text field, textarea, search | empty, filled, error, read-only, helper text, counter, clear |
| Password, OTP | show/hide, paste, expired, resend countdown, too many attempts |
| Select, combobox, date picker | open, selected, no results, loading, unavailable |
| Checkbox, radio, switch | on, off, mixed (checkbox), error |
| File upload | drag-over, progress, done, failed, wrong type or size |
| Chip, badge, status | one per project status, with text or an icon |
| Card, list row | selected, skeleton; swipe actions need a visible alternative |
| Table | sort, filter, select, bulk actions, pagination, empty, no results, loading, error, and its phone layout |
| Tabs, accordion, stepper | selected, open, complete, current, upcoming, error |
| Modal, drawer, sheet | long content, submitting, unsaved changes, where focus returns |
| Toast, banner, inline alert | info, success, warning, error; action; dismiss |
| Menu, tooltip | keyboard open, disabled item, destructive item |
| Avatar, image | fallback, loading, broken |
| Empty and error blocks | what happened, and one clear next step |

Loading: show nothing under 1 second, a skeleton for full pages, a spinner for one
area, and a progress indicator beyond about 10 seconds.

## Navigation

| Where | Pattern |
|---|---|
| Web, up to about 6 sections | top navigation |
| Web app or admin with many sections | persistent sidebar, grouped by task |
| Tablet | icon rail or collapsible sidebar |
| Mobile web | key links visible plus a menu, or a bottom bar if it feels like an app |
| Native phone | 3–5 bottom destinations, the rest under Profile or More |

Design each role's version if the roles see different items. Show the current item,
badges, and collapsed and overflow versions. Visible navigation beats hidden navigation.

## Token files

Use the Design Tokens Community Group format, version 2025.10. Values are objects;
older strings such as `"16px"` or `"#0066cc"` don't match the spec.

```json
{
  "color": {
    "$type": "color",
    "blue": {
      "700": { "$value": { "colorSpace": "srgb", "components": [0.114, 0.306, 0.847], "hex": "#1d4ed8" } }
    },
    "action": { "primary": { "$value": "{color.blue.700}", "$description": "Main button fill" } }
  },
  "space": { "$type": "dimension", "4": { "$value": { "value": 16, "unit": "px" } } }
}
```

- Layers: raw values → roles → component tokens, the last only where needed. Screens
  use roles, never raw values.
- Name by role (`color.text.secondary`), not by look (`color.grey`).
- For dark mode, put the role tokens in separate light and dark files with identical keys.
- Also write `tokens.css` with the same values as CSS variables, for developers with no
  token pipeline. Tool support for this format is partial, so test an import before
  promising one.

## Deliver it

Save `tokens.json`, `tokens.css` and `design-system.md` (rules, components, states and
measured contrast, and the component library mapping if there is one) in `design/`, and draw the system in section `02 Design System`.

On a Claude canvas, ask for the full component and state list by name; the default
system is small. Claude can also publish a separate, reusable Design System on paid
plans. Offer that only if the user wants to reuse it elsewhere: it lives outside the
canvas, and each design keeps the copy it was made with.
