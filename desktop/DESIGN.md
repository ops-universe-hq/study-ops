# Desktop design direction

**Status: approved.** All four steps of the build order are built: the three panes, the command palette, the shortcut sheet, saved problems and the assistant.

## What the research showed

Looked at in December 2026: Dribbble searches for desktop developer tools, coding dashboards, study trackers and command palettes, with four shots studied closely, plus Linear's write-up of its 2026 refresh and Raycast's manual.

| Source | Pattern worth using |
| --- | --- |
| [Portroom](https://dribbble.com/shots/27940953-Portroom-Dev-Server-Manager-for-Mac), a dev server manager | Sidebar runs up behind the window buttons, search sits in the title bar with its shortcut, one highlighted tile among quiet ones |
| [SchemaDock](https://dribbble.com/shots/27461058-SchemaDock-API-Migration-Review), an API review tool | Sidebar, dense list and code pane side by side, so choosing a row never loses your place |
| [Command Menu](https://dribbble.com/shots/26712295-Command-Menu-Dark-Mode) by Dmitry Sergushkin | Palette over a dimmed app, scope tabs, and a footer that teaches the shortcuts |
| [Margin](https://dribbble.com/shots/27987901-Margin-AI-Code-Editor-Developer-Tool-UI), an AI code editor | Explanations sit beside the lines they describe |
| [Linear's 2026 refresh](https://linear.app/now/behind-the-latest-design-refresh) | Navigation is dimmer than content; fewer, softer borders; fewer icons |
| [Raycast's action panel](https://manual.raycast.com/action-panel) | One key finds every action, each action shows its shortcut, Enter runs the main one |

**Left out on purpose:** glowing gradients behind content, glass panels, oversized statistics and decorative charts. They look good in a still image and get in the way of reading code.

## Direction: a quiet workbench

The solution is the brightest thing on screen. Everything else steps back.

```
┌───────────────┬──────────────────────┬────────────────────────────────┐
│ ● ● ●         │  Search or jump  ⌘K  │                                │
│ Platforms     │  Filter this list  / │ LeetCode #3                    │
│ LeetCode   18 │ 49 problems          │ Longest Substring Without…     │
│ Geeks…     17 │                      │ Medium  Sliding window         │
│ HackerRank 14 │ ▌Longest Substr…  #3 │                                │
│ Difficulty    │ ▌Medium         O(n) │ Approach                       │
│ Easy       12 │  Reverse Integer  #7 │ 1. Keep a window of…           │
│ Medium     24 │  Medium     O(log n) │                                │
│ Topic         │  Palindrome Num…  #9 │ C++  Python  JS  Java    Copy  │
│ Arrays     12 │  Easy       O(log n) │ class Solution {               │
├───────────────┴──────────────────────┴────────────────────────────────┤
│ ↑↓ Move   ↵ Read   / Search   C Copy code   ? All shortcuts           │
└───────────────────────────────────────────────────────────────────────┘
```

- **Hierarchy:** where am I (sidebar), what can I pick (list), what am I reading (reader). Below 1,000 px the sidebar collapses; below 800 px the list and reader take turns.
- **List rows, not cards:** many more problems per screen than the website grid, and easy to walk with arrow keys.
- **Filters live in the sidebar**, each with a count, and in the palette. **Saved** sits above them and combines with any filter. **Assistant** sits under it.
- **The assistant takes the reader's place** instead of adding a fourth pane, so the list stays put and one key swaps between solution and conversation. Each problem has its own conversation, kept until the app closes. The line under the question box always says where the question goes.
- **Reader:** approach first, then code, then the walkthrough. In a wide window the code sits beside the approach.

## Keyboard

| Key (Ctrl replaces ⌘ on Windows) | Action |
| --- | --- |
| ⌘K | Palette: problems, filters, themes and actions |
| ↑ ↓ or J K | Move through the list, with the reader following |
| Home, End | First or last problem |
| Enter, Esc | Move into the reader, back to the list |
| / or ⌘F | Filter the list |
| 1 to 4 | Switch solution language |
| C | Copy the code |
| S | Save or unsave the problem |
| A | Ask the assistant, or go back to the solution |
| ⌘Z | Undo removing a problem in the Saved view, while the message shows |
| ⌘B | Show or hide the sidebar |
| ? | All shortcuts |

Single-letter keys are off while typing. Everything also works with a mouse and a screen reader, with a visible focus ring.

## Colour, type and motion

- **Colour:** the website's tokens for both themes, with no desktop-only colours. The violet to cyan gradient is kept for the logo and the theme switch. Violet marks selection, cyan marks focus, and green, amber and red only ever mean difficulty.
- **Type:** Geist at 13 px for lists and 15 px for reading. Geist Mono for code, numbers and complexity.
- **Motion:** 120 to 200 ms, only fades and small moves. Moving with the keyboard is instant, with no animation to wait for. The system's reduced-motion setting turns it all off.

## Build order

1. Three-pane layout, keyboard list and reader (done)
2. Command palette and shortcut sheet (done)
3. Saved problems, stored on the computer (done)
4. Assistant screen (done; the paid plan check is still open in [PLAN.md](PLAN.md))

## Limits to design around

- Only one of the sample problems has a full write-up and code. The reader needs a good "write-up coming" state until the importer exists.
- The Pricing page puts the progress dashboard, streaks and stats in **Pro**, so they are not in this first design.
