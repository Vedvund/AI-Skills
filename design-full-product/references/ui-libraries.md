# UI component libraries

Designing around parts that already exist makes the build faster and the handoff
clearer. This is a shortlist of free React options. Licences, package names and most
install addresses were checked on 26 December 2026. Nothing was installed, and
performance and accessibility were not tested. Free tiers change, so check the linked
page before recommending one.

## Choose

1. **The project already has a component library** (shadcn/ui, MUI, Ant, its own): use
   that. Don't propose a replacement.
2. **Not React:** use the platform's own components. Transitions.dev is the only entry
   here that works in plain CSS.
3. **React with no library:** suggest **one** base from the table, as a question at
   Gate 1. Mixing bases gives you three versions of the same button.
4. Then add at most one chart library, one motion source and one showpiece detail, and
   only if an approved screen needs it.

| The project is | Base | Add if needed |
|---|---|---|
| Dashboard, admin or SaaS, Tailwind v4 | BoardUI | EvilCharts for charts |
| React without Tailwind | Arc UI | Transitions.dev |
| Tailwind v4 with a lot of motion, or an AI chat product | beUI | one Bencho or Liquid Glass UI detail |
| React Native or Expo | beUI Native | |
| An existing site, any framework | keep its own | Transitions.dev |

These pairings match on stack and licence. They haven't been tested together.

## Rules

- **Don't install anything while designing.** The project's files stay untouched. Put
  the commands in `handoff.md` for the developer. Install only if the user asks.
- **The design system still decides the look.** Restyle library parts with the project's
  tokens. A library's default look is not a visual direction.
- **Design the real thing.** Read the component's page for its parts, variants and
  states before drawing it. If a state from the inventory is missing in the library,
  design it and mark it "custom".
- **Free items only,** unless the user has a paid plan. Never design a screen around a
  paid component without saying so.
- **Map every component** in `design-system.md`: component → library item or "custom" →
  what changes → which screens use it.
- **Accessibility is still yours to check:** contrast, focus, target size and reduced
  motion, on every part used.
- Motion and glass effects go on one or two moments, never on dense text or tables.

## The libraries

### BoardUI: dashboards and SaaS
- **Free:** tables and data grid, stat cards, sidebar, command palette, modal, drawer,
  toast, date pickers, file upload, settings modal, auth card, basic agent chat, two
  chart cards. **Paid:** other chart cards, calendar, project board, templates.
- **Needs:** React 19, Tailwind v4 (built on React Aria). **Licence:** MIT for free items.
- **Install:** `npx boardui@latest init --yes`, then `npx boardui@latest add <name> --yes`
- **Agents:** MCP server `npx -y boardui@latest mcp`
- [Site](https://www.boardui.com/) · [Component list](https://www.boardui.com/llms.txt)

### Arc UI: everyday controls without Tailwind
- **Free:** button, dialog, menu, tabs, toasts, date picker, combobox, switch, line and
  donut charts, blocks such as sign in and FAQ. **Paid:** full screens, AI chat, scheduler.
- **Needs:** React 19, Motion, CSS modules. **Licence:** MIT for free items.
- **Install:** `npx shadcn@latest add @uiarc/arc-foundation` once, then
  `npx shadcn@latest add @uiarc/button`
- [Site](https://uiarc.dev/) · [Licence](https://uiarc.dev/license) · [GitHub](https://github.com/kuratlielia/uiarc)

### beUI and beUI Native: animated components
- **Free:** components, charts, micro-interactions, AI chat parts and page blocks.
  beUI Native has 62 React Native components.
- **Needs:** React 19, Tailwind v4 and Motion. Native needs Reanimated, Gesture Handler
  and Uniwind. **Licence:** MIT, both.
- **Install:** `npx shadcn@latest add @beui/<name>`. For Native, copy the source using
  the [setup guide](https://beui.dev/docs/native-setup.md).
- [Component list](https://beui.dev/llms.txt) · [GitHub](https://github.com/starc007/ui-components) · [Native](https://github.com/starc007/beui-native)

### EvilCharts: animated charts
- **Free:** area, line, bar, composed, radar, pie, radial, sankey, heatmap.
- **Needs:** React, shadcn/ui, Tailwind; uses Recharts or ECharts. **Licence:** MIT.
- **Install:** `npx shadcn@latest add @evilcharts/recharts-area-chart` (or `echarts-…`)
- Test with real data volumes. Its reduced-motion support is not confirmed.
- [Docs](https://evilcharts.com/docs) · [GitHub](https://github.com/legions-developer/evilcharts)

### Transitions.dev: motion for UI you already have
- **Free:** CSS recipes for menus, modals, panels, card resize, badges, success and error.
  **Paid:** some recipes, such as sidebar collapse and stepper progress.
- **Needs:** nothing; React versions are optional.
- **Licence:** its own. Personal and commercial products are fine. You can't republish
  the collection as a competing library, and using it inside templates or starter kits
  needs a paid plan. If the project **is** a template or UI kit, don't use the free tier.
- **Install:** `npx transitions-dev add --free`
- [Site](https://transitions.dev/) · [Terms](https://transitions.dev/terms.html)

### Bencho: one memorable interaction
- **Free:** blocks such as tilt card, magnifying dock, image compare, signature pad,
  slide to confirm, one-time code.
- **Needs:** React, TypeScript, framer-motion. **Licence:** MIT, except its name, logo
  and site photos; third-party material keeps its own licence.
- **Install:** copy the block's folder, then `npm install framer-motion lucide-react`
- Not a base for forms or tables. Slide to confirm needs a tap or button alternative.
- [Site](https://bencho.dev/) · [GitHub](https://github.com/cabralorenzo/bencho)

### Liquid Glass UI: glass effects on the web
- **Free:** buttons, tabs, cards, dialog, menus, select, slider, switch, checkbox.
- **Needs:** React 19, Tailwind v4, WebGL2 with a CSS fallback. It depends on beta
  packages. **Licence:** MIT.
- **Install:** `npx shadcn@latest add https://liquidglass.onemorethink.dev/r/liquid-glass.json`
- Several projects have similar names; this is `bilalgursen/liquid-glass`. Avoid it on
  dense screens, and test contrast, phones, Safari and Firefox. Native iOS apps should
  use Apple's own glass material.
- [GitHub](https://github.com/bilalgursen/liquid-glass)

## Don't suggest by default

- **Kobra:** its [pricing page](https://kobra.systems/pricing) limits the free
  components to personal use. Fine for a personal project; otherwise it needs a paid plan.
- **HorizonX:** a paid subscription, with no confirmed free plan.
