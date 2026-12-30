---
name: "MedVault — Midnight Neumorphic"
description: "Dark midnight-blue neumorphic healthcare SaaS design system for MedVault — Patient Record Locker."
---

## Overview

MedVault is a secure digital medical document locker built for patients and caregivers. The interface evokes a calm, trustworthy, high-precision clinical vault—combining deep midnight-blue surfaces, soft neumorphic elevation, and crisp #69B9FF blue accents with generous breathing room and clear visual hierarchy.

The design style blends **Neomorphism** (soft extruded cards, dual light/dark depth shadows, gentle top-edge border highlights) with **Corporate / Modern** healthcare clarity. Avoid excessive neon glows, busy gradients, or visual clutter.

## Colors

The palette pairs deep midnight-blue grounds (`#080E19` and `#111E30`) with a luminous sky-blue primary accent (`#69B9FF`) reserved for primary actions, active navigation, and interactive focus states. Semantic green and warm amber are used strictly for document status indicators (`Current` and `Outdated`) and validation feedback.

- **Background / Surface (`#080E19`):** Main application canvas.
- **Secondary Surface (`#111E30`):** Elevated neumorphic cards, sidebar, modals, and document rows.
- **Primary Accent (`#69B9FF`):** Primary CTAs, active nav highlights, links, and focus rings, paired with deep navy `#001D33` text for high contrast.
- **Text Hierarchy:** Crisp `#FFFFFF` primary text, `#AAB8C8` secondary text, and `#718096` muted metadata.

```yaml
colors:
  primary: "#69B9FF"
  on-primary: "#001D33"
  primary-container: "#003354"
  on-primary-container: "#CEE5FF"
  secondary: "#AAB8C8"
  on-secondary: "#080E19"
  surface: "#080E19"
  surface-container-low: "#0C1524"
  surface-container: "#111E30"
  surface-container-high: "#16263D"
  surface-container-highest: "#1C304D"
  on-surface: "#FFFFFF"
  on-surface-variant: "#AAB8C8"
  outline: "#718096"
  outline-variant: "#1E304A"
  success: "#34D399"
  on-success: "#052E16"
  warning: "#FBBF24"
  on-warning: "#281800"
  error: "#F87171"
  on-error: "#410002"
```

## Typography

**Poppins** serves as the primary typeface across display headlines, section titles, body copy, and document metadata, delivering geometric precision and approachable clarity. **Spline Sans Mono** is used sparingly for file extensions, timestamps, and record identifiers.

```yaml
typography:
  display-lg:
    fontFamily: "Poppins"
    fontSize: 44px
    fontWeight: 700
    lineHeight: 52px
    letterSpacing: -0.5px
  display-lg-mobile:
    fontFamily: "Poppins"
    fontSize: 30px
    fontWeight: 700
    lineHeight: 38px
    letterSpacing: -0.25px
  headline-lg:
    fontFamily: "Poppins"
    fontSize: 28px
    fontWeight: 600
    lineHeight: 36px
    letterSpacing: -0.25px
  headline-md:
    fontFamily: "Poppins"
    fontSize: 22px
    fontWeight: 600
    lineHeight: 30px
    letterSpacing: -0.15px
  title-lg:
    fontFamily: "Poppins"
    fontSize: 18px
    fontWeight: 600
    lineHeight: 26px
    letterSpacing: 0px
  title-md:
    fontFamily: "Poppins"
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
    letterSpacing: 0px
  body-lg:
    fontFamily: "Poppins"
    fontSize: 16px
    fontWeight: 400
    lineHeight: 26px
    letterSpacing: 0px
  body-md:
    fontFamily: "Poppins"
    fontSize: 14px
    fontWeight: 400
    lineHeight: 22px
    letterSpacing: 0px
  label-lg:
    fontFamily: "Poppins"
    fontSize: 14px
    fontWeight: 600
    lineHeight: 20px
    letterSpacing: 0.1px
  label-md:
    fontFamily: "Poppins"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 16px
    letterSpacing: 0.2px
  label-sm:
    fontFamily: "Poppins"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 14px
    letterSpacing: 0.3px
  mono-sm:
    fontFamily: "Spline Sans Mono"
    fontSize: 12px
    fontWeight: 500
    lineHeight: 16px
    letterSpacing: 0.2px
```

## Layout & Spacing

Desktop applications use a hybrid shell: a compact 240px left vertical sidebar, a 72px top header, and a spacious fluid central content area capped at `1360px` max-width. Mobile and tablet viewports collapse the sidebar into an accessible slide-over drawer and stack multi-column grids cleanly to a single column. All spacing follows a strict 4px/8px grid.

```yaml
spacing:
  gutter-xs: 4px
  gutter-sm: 8px
  gutter-md: 16px
  gutter-lg: 24px
  gutter-xl: 32px
  section: 48px
  page-margin: 24px
```

## Elevation & Depth

Hierarchy is expressed through **Neumorphic Tonal Elevation** rather than heavy drop shadows or bright borders:

- **Outer & Inner Neumorphic Shadows:** Elevated cards on `#080E19` use `#111E30` fill, a subtle `1px` `#1E304A` border with a soft top highlight (`rgba(105, 185, 255, 0.08)`), and a diffused dark shadow (`0 12px 28px rgba(3, 7, 14, 0.65)`).
- **Inset Wells:** Inputs, search bars, and icon wells use `surface-container-low` (`#0C1524`) with subtle inner shadows (`inset 0 2px 6px rgba(3, 7, 14, 0.7)`).
- **Hover Elevation:** Interactive cards and document rows lift gently (`-translate-y-0.5`) with a `#69B9FF/30` border highlight.

## Shapes

Generous, approachable rounded corners reinforce the calm healthcare vault aesthetic.

```yaml
rounded:
  sm: 6px
  DEFAULT: 12px
  md: 16px
  lg: 20px
  xl: 24px
  full: 9999px
```

## Motion & Micro-interaction

Motion is smooth, calm, and purposeful. Hover states, dropdowns, and modals animate `transform`, `opacity`, and color only, and honour `prefers-reduced-motion`.

```yaml
motion:
  state-change:
    duration: 150ms
    delay: 0ms
    timingFunction: ease-out
  surface-enter:
    duration: 240ms
    delay: 0ms
    timingFunction: cubic-bezier(0.2, 0, 0, 1)
  surface-exit:
    duration: 160ms
    delay: 0ms
    timingFunction: cubic-bezier(0.3, 0, 1, 1)
```

## Voice & Content Strategy

- **Tone of voice:** Calm, reassuring, clear, and respectful. Avoid medical jargon, diagnosis claims, or ungrounded compliance badges.
- **Capitalisation:** Sentence case for body copy and descriptions; title case for primary navigation, headings, and action buttons (`Upload Document`, `Edit Profile`).
- **Status Terminology:** Use `Current` (green dot) and `Outdated` (amber dot) consistently.
- **Dates & Metadata:** Format dates clearly (`Dec 18, 2026`) and file types in uppercase (`PDF`, `PNG`, `JPG`).

## Components

Component implementations live as individual HTML sticker sheet files in
`components/`. Each file contains the canonical, styled HTML components with
`<!-- COMPONENT: name -->` comment markers. Read each file before use.

- **Button** → `@components/button.html` — `button-primary`, `button-icon`, `button-with-icon`
- **Card** → `@components/card.html` — `card-elevated`, `card-action`, `card-interactive`, `card-interactive-2`
- **Input Field** → `@components/input-field.html` — `input-field-text`, `input-field-icon`
- **Modal** → `@components/modal.html` — `modal-standard`, `modal-alert`, `modal-drawer`
- **Table** → `@components/table.html` — `table-standard`, `table-interactive`, `table-selectable`
