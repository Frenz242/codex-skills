# Build and check a Fluent v9 dashboard

Apply [Microsoft's Fluent UI React Insights and Training](https://learn.microsoft.com/en-us/shows/fluent-ui-insights/) to the selected views. Use the [v9 documentation](https://react.fluentui.dev/) and installed public types for current APIs. Check React support, actual exports and the lockfile before adding dependencies. Avoid deep imports and unstable hooks when a public composition works.

## Theme and data colors

Wrap the dashboard in a shared `FluentProvider` or reuse the host's provider. Pass the appropriate `dir` and theme. Start with `webLightTheme` and `webDarkTheme`. Persist **System**, **Light** or **Dark** separately from the resolved theme. In System mode subscribe to `prefers-color-scheme` changes, clean up listeners and tolerate unavailable storage. Switching themes should preserve filters, focus and open details.

For custom branding, derive a complete `BrandVariants` ramp (10 through 160 in steps of 10) from the chosen accent. Use `createLightTheme` and `createDarkTheme` with the ramp and check both results, especially brand foregrounds on dark surfaces. Keep theme objects stable across ordinary renders. Scope a nested provider only to a deliberate theme boundary.

Use semantic `tokens` for surfaces, foregrounds, strokes, interactive states, spacing, typography, radii and elevation. For example, pair `colorNeutralBackground1` with `colorNeutralForeground1` on primary surfaces. Maintain a separate [data palette](ux-patterns.md#theme-and-color-identity) for categories and scales. Verify chart axes, tooltip surfaces, focus, selected states and portaled content under each theme and forced colors.

See [theming in v9](https://learn.microsoft.com/en-us/shows/fluent-ui-insights/fluent-ui-insights-theming-in-v9) and [theme examples](https://storybooks.fluentui.dev/react/?path=/docs/concepts-developer-theming--docs).

## Style the layout and slots

Prefer built-in size, appearance, state and icon props. Define Griffel `makeStyles` at module scope and call its hook in the component. Use [mergeClasses](https://griffel.js.org/react/api/merge-classes/) for ordered atomic overrides, for example `mergeClasses(styles.card, selected && styles.selected, className)`. Later conflicting Griffel rules win. Avoid concatenating generated class names. Use supported shorthands or explicit longhands. Keep data-dependent dimensions in scoped CSS variables or narrow inline values.

Use grid or flex for the shell, logical spacing and a shrinkable report track such as `minmax(0, 1fr)`. Give chart and table containers `minWidth: 0`. Wrap controls and use available content width to decide when to stack. Size the rail and main region together. Test long localized labels and zoom before fixing dimensions.

Target documented slots with shorthand content or a props object, for example `icon={{ className: styles.icon, children: <FilterRegular /> }}`. Preserve slot props, handlers, semantics and refs when replacing markup. Avoid generated selectors, private DOM structure and global overrides. Keep focus rings distinct from hover and selection.

See [styling and theming training](https://learn.microsoft.com/en-us/shows/fluent-ui-insights/fluent-ui-trainings-styling-components-theming), [styling components](https://storybooks.fluentui.dev/react/?path=/docs/concepts-developer-styling-components--docs) and [slot customization](https://storybooks.fluentui.dev/react/?path=/docs/concepts-developer-customizing-components-with-slots--docs).

## Control state and anchor overlays

Use controlled props for shared state and read the callback's data argument, such as `onOpenChange={(_, data) => setOpen(data.open)}`. Use defaults for genuinely local, uncontrolled state. Avoid mixing the two modes. Keep the trigger a single focusable control. Custom triggers must forward the ref and injected ARIA attributes, merge handlers and avoid nested buttons.

Start with Fluent's position defaults. For a specific alignment use a shorthand such as `below-start` or a supported longhand such as `positioning={{ position: 'below', align: 'start', offset: { mainAxis: 8 } }}`. Prefer logical before/after and start/end over manually calculated page coordinates. Use a mounted `target` for a separate anchor, such as a tour stop.

Keep flipping and shifting available. In constrained panels use `flipBoundary` to determine when to change sides and `overflowBoundary` to constrain overflow. Consider `fallbackPositions` and `autoSize` with scrollable content where supported. Prefer normal portaling to escape clipping. If a host needs a custom mount node, verify theme scope, stacking and focus. After rail changes or a moving chart target, check alignment and use the supported positioning ref's `updatePosition()` if automatic updates miss the movement. Close or retarget when the anchor disappears.

See [state and triggers](https://learn.microsoft.com/en-us/shows/fluent-ui-insights/fluent-ui-trainings-core-concepts-state-management-triggers-api), [advanced slots and positioning](https://learn.microsoft.com/en-us/shows/fluent-ui-insights/fluent-ui-react-trainings-advanced-slots-design-positioning-api) and [positioning examples](https://storybooks.fluentui.dev/react/?path=/docs/concepts-developer-positioning-components--docs).

## Verify the chosen patterns

- Change OS appearance while in System, then with an explicit override. Reload and repeat with storage blocked. Compare the same selected series in the plot, table, legend and popup.
- Open overlays near each viewport edge and inside a scrolling panel. Scroll, resize, zoom, change direction and toggle navigation. Confirm the intended anchor stays clear, content fits, Escape dismisses the active layer and focus returns appropriately.
- Walk only the [controls in use](fluent-components.md). Try fast typing with out-of-order responses, clearing, no matches, selecting and removing tags, and restoring committed filters. Check accessible names, focus order and announcements, including failed actions. Verify a dismissed hint or expired toast never removes the only explanation or recovery path.
- Test any external component against the same data and interactions as its fallback, including keyboard, touch and reduced motion. Follow [Microsoft's accessibility training](https://learn.microsoft.com/en-us/shows/fluent-ui-insights/fluent-ui-react-trainings-accessibility-basics) and report what was actually exercised.
