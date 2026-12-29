# Frenz-Dashboard — design the interactions

## Apply the UX

Check [prior attempts and requested changes](../../references/component-history.md#read-before-choosing). Select controls for each task from the full Fluent UI React v9 catalog. Consult the [component examples](../../references/fluent-components.md) when relevant. Record which state belongs to the route, which is a saved preference and which is temporary. For anchored controls identify the trigger, target, dismissal and focus destination.

Consult the relevant sections of [ux-patterns.md](../../references/ux-patterns.md) for the reusable design decisions and their source. Apply the patterns to the current data and audience.

- Summary-to-detail hierarchy, comfortable cards and readable typography; navigation only where the sections warrant it.
- Make each dashboard navigation menu collapsible on desktop and mobile, with a toggle that stays reachable in either state. For a shared left menu, start desktop with grouped links and collapse in place to a single-column Fluent icon rail. Start small screens with the menu closed. Use the [navigation patterns](../../references/ux-patterns.md#collapsible-navigation-and-reusable-components) for direct links, focus and independent preferences.
- Keep nearby plain-English callouts for tags, warnings and unusual terms. Offer a short first-visit introduction on landing and key views, and an on-demand tour for each distinct view. Follow [guided help](../../references/guided-help.md) when building or changing a view, its controls or the data it explains.
- Sortable tables and pagination for every table list, with a rows-per-page selector that remembers the user's last explicit choice across the site.
- System/Light/Dark modes with a visible selector and persisted preference.
- Vivid semantic tokens for accents and data, readable neutral surfaces, named categories and exact values. Keep category identity consistent across views.
- Shared scope, useful filters and discoverable reset behavior.
- Click/tap detail that stays open, works with keyboard access and fits small screens.
- Shareable links restore the section, filters, sort, page, page size and open entry on direct load, reload and Back/Forward without reverting saved records or replaying mutations. Use fragment routing when the host cannot serve a clean route directly.
- Dismissible notices for missing entry IDs; closing details removes the entry parameter while preserving a directly opened view.

Read [url-state-contract.md](../../references/url-state-contract.md) before implementing navigation or tables. Document the site's concrete URL contract and test the state and routing scenarios described there. Reuse its state helper or equivalent project-native logic, along with shared navigation, table, pagination, detail and callout components where practical.

Suggest comparisons, exports or additional exploration controls only when they help the task. Editable records require a real user need and authorization; they are not a default dashboard feature.
