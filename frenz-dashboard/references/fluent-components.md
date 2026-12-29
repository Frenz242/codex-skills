# Choose Fluent v9 components by task

Start with what the user needs to do. Consider the full [Fluent UI React v9 catalog](https://react.fluentui.dev/), including components absent from the examples below. Choose by interaction, accessibility, available space and fit with the host. Reuse compatible project controls and verify the installed public APIs. Before adding another library, check whether a Fluent component or a composition of Fluent primitives already meets the need.

## Navigate between views

For a shared left menu, implement the [navigation contract and checks](ux-patterns.md#collapsible-navigation-and-reusable-components) with [Nav](https://storybooks.fluentui.dev/react/?path=/docs/components-nav--docs).

1. Use a labeled `Nav` or inline `NavDrawer` with `NavDrawerBody`. Give each `NavItem` a stable `value`, real `href` and a distinct icon from `@fluentui/react-icons`. Use `NavSectionHeader` for headings. Where disclosure helps, use `NavCategory`, `NavCategoryItem` and a `NavSubItemGroup` of `NavSubItem` links. Keep a category toggle separate from a destination.
2. Drive `selectedValue` and, for nested links, `selectedCategoryValue` from the validated route. Manage `openCategories` separately. Keep native modified clicks and opening in another tab. Let one router commit navigation. Never push twice from selection and link handlers.
3. Keep a labeled `Hamburger` outside the disappearing content. Compose the rail as a compact presentation of the same destinations in a narrower grid track. Keep the navigation mounted in rail mode since closing a drawer hides its contents. Include child destinations even if their group was closed. Preserve group names with visually hidden headings. Give each icon link the full destination name and show it on hover and keyboard focus. Render only one active set of links.
4. On small screens, use in-flow navigation under the toggle. Keep the report full width, allow long links to wrap and preserve separate mobile and desktop preferences. Test the last link, the active indicator, focus and the actual width gained on collapse.

For a hierarchy such as Reports → Regions → West, use [Breadcrumb](https://storybooks.fluentui.dev/react/?path=/docs/components-breadcrumb--docs) with linked ancestors and a clearly marked current item. Derive it from the route. Keep the current item visible and intermediate levels reachable through overflow. Omit it for flat peer views. Reserve `Menu` for commands.

## Filter and inspect

- Use a labeled [SearchBox](https://storybooks.fluentui.dev/react/?path=/docs/components-searchbox--docs) for free text. For [typeahead](https://storybooks.fluentui.dev/react/?path=/story/components-searchbox--typeahead), compose it with a listbox of named options. Keep focus on the input with combobox semantics, `aria-autocomplete="list"`, `aria-expanded`, `aria-controls` and `aria-activedescendant` pointing only to a mounted active option. Arrow keys move the highlight, Enter accepts, Escape closes, and pointer or touch selection must survive blur. For choosing a fixed option, consider a filtering `Combobox`.
- Keep draft text, active suggestion and committed filter distinct. Debounce remote requests, cancel or ignore stale results after edits, clear or dismissal, and announce loading, result count, empty and failure states without interrupting typing. Check that a late response cannot reopen the list or commit a result.
- For multiple removable filters, use [TagPicker](https://storybooks.fluentui.dev/react/?path=/docs/components-tagpicker--docs) with a labeled input, group of dismissible tags and option list. Control `selectedOptions` by ID. Prevent duplicate selections, support keyboard removal and keep focus usable after removal or reset. Explain any unusual tag meaning nearby.
- Commit changes through the [URL contract](url-state-contract.md). Extend and test the single-value filter schema before sharing search or multiple IDs. Exclude sensitive text and transient suggestions. Reset pagination on filter changes. Use `Table` for ordinary lists and `DataGrid` when cell navigation or row selection helps. Apply the [site's sorting and pagination rules](ux-patterns.md#sortable-paginated-tables) to both.

## Explain and give feedback

| Reader need | Pattern |
| --- | --- |
| Understand a field or metric | Use [InfoLabel](https://storybooks.fluentui.dev/react/?path=/docs/components-infolabel--docs) with `info` for secondary help such as how a rate is calculated. Associate the label with the input when present. Keep required instructions and consequential warnings visible. |
| Identify an icon or read a short hint | Use [Tooltip](https://storybooks.fluentui.dev/react/?path=/docs/components-tooltip--docs) on hover and focus. Use `relationship="label"` when it supplies the name, `"description"` for extra context. Keep icon actions named even on touch. Use a popover for interactive content. |
| Learn a workflow | Anchor [TeachingPopover](https://storybooks.fluentui.dev/react/?path=/docs/components-teachingpopover--docs) to the active stop. Use a carousel for several steps at one anchor. For a moving tour, update the target per stop and preserve the [guided help](guided-help.md) rules for replay, dismissal and focus. |
| Confirm a short-lived outcome | Send a [Toast](https://storybooks.fluentui.dev/react/?path=/docs/components-toast--docs) through `useToastController` to the corresponding `Toaster`, e.g. after a successful link copy. Avoid stealing focus and duplicate notifications. Keep failures requiring action and missing-entry notices in a visible `MessageBar` with a recovery or dismiss action. |

## When Fluent composition falls short

Consider [Kokonut UI](https://github.com/kokonut-labs/kokonutui) for a specific interaction gap. For example, a scheduler comparing working hours across cities may benefit from a [time zone planner](https://kokonutui.com/docs/inputs/timezone-planner). A single reporting-zone choice only needs a Fluent selector.

Inspect the exact component's license, source, Tailwind, Motion and registry dependencies before adoption. Isolate its styles and state, reuse Fluent tokens and preserve keyboard, touch and reduced-motion operation. Record the benefit, added cost and a simpler fallback, such as linked time fields with a readable comparison table. Keep Fluent if the gain is decorative or the fallback works equally well.
