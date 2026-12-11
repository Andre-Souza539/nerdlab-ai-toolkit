---
name: "NerdLab Design System"
description: "Minimalist, architectural design system for NerdLab institutional web properties serving mid-sized companies."
---

## Overview

The **NerdLab Design System** establishes a calm, precise, and technically credible visual language for mid-sized enterprises evaluating software engineering and digital architecture partners. Rooted in architectural minimalism and editorial clarity, it avoids decorative noise—no heavy drop shadows, no glassmorphism, no ornamental gradients, and no marketing clichés. Hierarchy is driven by crisp typographic contrast, generous negative space, and subtle 1px hairline rules.

- **Brand Personality:** Direct, technical, reliable, and uncluttered.
- **Target Audience:** Operations directors, CTOs, and business leaders at mid-sized companies (`empresas de médio porte`).
- **Default Theme Polarity:** Light mode (`#F9F9FA` background, `#FFFFFF` elevated cards, `#1A1C1D` primary ink), with semantic dark tokens defined for future expansion.

## Colors

The palette pairs an achromatic architectural charcoal (`primary: #000000` / `#1B1B1D`) with a crisp technical cobalt (`secondary: #0453CD`) reserved strictly for interactive links, focus rings, and key calls to action. Semantic status colors (`success`, `warning`, `error`) are used exclusively for form validation and system feedback—never decoratively.

- **Primary & Neutrals:** High-contrast ink and flat neutral surfaces (`surface-container-lowest` `#FFFFFF` through `surface-container-highest` `#E2E2E3`) create clean separation without heavy borders or shadows.
- **Secondary (Technical Cobalt):** `#0453CD` provides >= 4.5:1 contrast with white text (`on-secondary: #FFFFFF`) and strong visibility on light surfaces.
- **Accessibility & Contrast:** All `on-<role>` pairs meet WCAG 2.2 AA (>= 4.5:1 for normal text, >= 3:1 for large text and UI components). Focus indicators use a 2px solid `secondary` ring with 2px offset.

```yaml
colors:
  accent: "#0453CD"
  success: "#166534"
  on-success: "#FFFFFF"
  success-container: "#DCFCE7"
  on-success-container: "#14532D"
  warning: "#92400E"
  on-warning: "#FFFFFF"
  warning-container: "#FEF3C7"
  on-warning-container: "#78350F"
  light:
    primary: "#000000"
    on-primary: "#FFFFFF"
    primary-container: "#1B1B1D"
    on-primary-container: "#E2E2E3"
    secondary: "#0453CD"
    on-secondary: "#FFFFFF"
    secondary-container: "#EEF0FF"
    on-secondary-container: "#002B73"
    tertiary: "#303032"
    on-tertiary: "#FFFFFF"
    error: "#BA1A1A"
    on-error: "#FFFFFF"
    error-container: "#FFDAD6"
    on-error-container: "#93000A"
    background: "#F9F9FA"
    on-background: "#1A1C1D"
    surface: "#F9F9FA"
    surface-dim: "#DADADB"
    surface-bright: "#FFFFFF"
    surface-container-lowest: "#FFFFFF"
    surface-container-low: "#F3F3F4"
    surface-container: "#EEEEEF"
    surface-container-high: "#E8E8E9"
    surface-container-highest: "#E2E2E3"
    on-surface: "#1A1C1D"
    surface-variant: "#E4E1E6"
    on-surface-variant: "#47464A"
    outline: "#737277"
    outline-variant: "#C8C6CA"
  dark:
    primary: "#C8C6C8"
    on-primary: "#303032"
    primary-container: "#111113"
    on-primary-container: "#E2E2E3"
    secondary: "#B2C5FF"
    on-secondary: "#002B73"
    secondary-container: "#0453CD"
    on-secondary-container: "#EEF0FF"
    tertiary: "#CEC4C2"
    on-tertiary: "#342F2E"
    error: "#FFB4AB"
    on-error: "#690005"
    error-container: "#93000A"
    on-error-container: "#FFDAD6"
    background: "#121415"
    on-background: "#E2E2E3"
    surface: "#121415"
    surface-dim: "#121415"
    surface-bright: "#37393A"
    surface-container-lowest: "#0C0E0F"
    surface-container-low: "#1A1C1D"
    surface-container: "#1E2021"
    surface-container-high: "#282A2B"
    surface-container-highest: "#333536"
    on-surface: "#E2E2E3"
    surface-variant: "#47464A"
    on-surface-variant: "#C8C6CA"
    outline: "#919095"
    outline-variant: "#47464A"
```

## Typography

A dual-family system pairing **Inter** for all headlines and body copy with **IBM Plex Mono** for section indices, technical metadata, form validation hints, and structured labels. Every level larger than `32px` defines a `-mobile` counterpart for responsive viewports.

- **Line Length:** Body paragraphs are constrained to `45–75` characters (`max-w-prose`).
- **Iconography:** Uses **Material Symbols Outlined** (`20px` default, `18px` inside compact buttons/badges) with uniform stroke weight. Never use emojis as UI icons.

```yaml
typography:
  display-lg:
    fontFamily: "Inter"
    fontSize: 48px
    fontWeight: 600
    lineHeight: 56px
    letterSpacing: -1px
  display-lg-mobile:
    fontFamily: "Inter"
    fontSize: 32px
    fontWeight: 600
    lineHeight: 38px
    letterSpacing: -0.5px
  headline-lg:
    fontFamily: "Inter"
    fontSize: 36px
    fontWeight: 600
    lineHeight: 44px
    letterSpacing: -0.75px
  headline-lg-mobile:
    fontFamily: "Inter"
    fontSize: 28px
    fontWeight: 600
    lineHeight: 34px
    letterSpacing: -0.5px
  headline-md:
    fontFamily: "Inter"
    fontSize: 24px
    fontWeight: 600
    lineHeight: 32px
    letterSpacing: -0.25px
  title-lg:
    fontFamily: "Inter"
    fontSize: 20px
    fontWeight: 600
    lineHeight: 28px
    letterSpacing: -0.15px
  title-md:
    fontFamily: "Inter"
    fontSize: 16px
    fontWeight: 600
    lineHeight: 24px
    letterSpacing: 0px
  body-lg:
    fontFamily: "Inter"
    fontSize: 18px
    fontWeight: 400
    lineHeight: 28px
    letterSpacing: 0px
  body-md:
    fontFamily: "Inter"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
    letterSpacing: 0px
  body-sm:
    fontFamily: "Inter"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
    letterSpacing: 0px
  label-lg:
    fontFamily: "Inter"
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
    letterSpacing: 0.1px
  label-md:
    fontFamily: "IBM Plex Mono"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 16px
    letterSpacing: 0.4px
  label-sm:
    fontFamily: "IBM Plex Mono"
    fontSize: 12px
    fontWeight: 400
    lineHeight: 16px
    letterSpacing: 0.5px
```

## Layout & Spacing

Mobile-first responsive layout built on a `4px` base unit and `8px` primary rhythm:
- **Containers:** Centered `max-w-6xl` (`1152px`) container with `16px` horizontal padding on mobile (`390px`), `24px` on tablet (`768px`), and `32px` on desktop (`1280px`).
- **Grid System:** Single-column stack on mobile; `12`-column CSS Grid on desktop (`lg:grid-cols-12`) with `24px` (`gap-6`) or `32px` (`gap-8`) gutters. The Home hero uses an asymmetric `4:8` (`lg:col-span-5` + `lg:col-span-7`) split.
- **Breakpoints:** Mobile `< 640px`, Tablet `sm: 640px` / `md: 768px`, Desktop `lg: 1024px` / `xl: 1280px`.

```yaml
spacing:
  gutter-xs: 4px
  gutter-sm: 8px
  gutter-md: 16px
  gutter-lg: 24px
  gutter-xl: 32px
  section-sm: 48px
  section-lg: 80px
  page-margin: 24px
```

## Elevation & Depth

Flat architectural hierarchy—no drop shadows, no blur/glassmorphism, and no decorative gradients:
- **Tonal Layers:** Page canvas sits on `surface` (`#F9F9FA`), primary content cards sit on `surface-container-lowest` (`#FFFFFF`), and secondary callout bands sit on `surface-container-low` (`#F3F3F4`).
- **Hairline Borders:** Structural separation uses `1px solid` borders with `outline-variant` (`#C8C6CA`).
- **Interaction States:**
  - **Hover:** Subtle surface shift (`surface-container-low` or `primary-container`) or underline activation on text links.
  - **Focus:** `2px` solid `secondary` (`#0453CD`) outline with `2px` offset (`focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-light-secondary focus-visible:ring-offset-2`).
  - **Active:** `1px` downward press or deepened fill without layout shift.
  - **Disabled:** `opacity-50` with `cursor-not-allowed` and muted `outline` text.

## Shapes

Sharp architectural corners reinforce technical precision:
- Buttons, inputs, and cards use `4px` (`rounded-sm`) or `6px` (`rounded`).
- Avoid pill-shaped (`rounded-full`) containers except for small status dots or circular social icon buttons where appropriate.

```yaml
rounded:
  none: 0px
  sm: 4px
  DEFAULT: 6px
  md: 8px
  lg: 12px
  full: 9999px
```

## Motion & Micro-interaction

Motion is restrained, functional, and respects `prefers-reduced-motion`. Only `color`, `background-color`, `border-color`, `opacity`, and `transform` are animated—never layout geometry.

```yaml
motion:
  state-change:
    duration: 120ms
    delay: 0ms
    timingFunction: ease-out
  surface-enter:
    duration: 200ms
    delay: 0ms
    timingFunction: cubic-bezier(0.2, 0, 0, 1)
```

## Voice & Content Strategy

- **Tone of Voice:** Clear, objective, and engineering-focused in Portuguese (`pt-BR`). Avoids hyperbolic claims ("revolucionário", "transformação sem precedentes").
- **Capitalisation:** Sentence case for all headings, navigation links, form labels, and buttons.
- **Action Labels:** Verb-driven and specific (e.g., `Solicitar diagnóstico`, `Enviar mensagem`, `Conhecer a NerdLab`).
- **Placeholders & Integrity:** Never invent client names, testimonials, or commercial metrics. Mark any editable business-specific copy clearly with `[Placeholder: ...]`.

## Components

Component implementations live as individual HTML sticker sheet files in
`components/`. Each file contains the canonical, styled HTML components with
`<!-- COMPONENT: name -->` comment markers. Read each file before use.

- **Button** → `@components/button.html` — `button-primary`, `button-icon`, `button-with-icon`
- **Card** → `@components/card.html` — `card-elevated`, `card-action`, `card-interactive`, `card-interactive-2`
- **Input Field** → `@components/input-field.html` — `input-field-text`, `input-field-icon`
- **Navigation** → `@components/navigation.html` — `navigation-default`
- **Typography** → `@components/typography.html` — `typography-display`, `typography-body`, `typography-label`

## Do's and Don'ts

- **Do:** Use `1px` `outline-variant` hairline borders and generous whitespace to organize sections.
- **Do:** Pair every form input with a visible `<label>`, `aria-describedby` helper/error text, and clear validation feedback.
- **Don't:** Use gradients, glassmorphism (`backdrop-blur`), heavy box-shadows, or decorative floating badges.
- **Don't:** Nest containers more than two levels deep or invent unverified commercial numbers.
