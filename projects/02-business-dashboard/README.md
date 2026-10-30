# Business Sales Dashboard

A dependency-free, bilingual static dashboard over deterministic **synthetic** 2025 orders. It computes revenue, order count, units, average order, monthly totals, and product rankings from the same records. Date/category/region filters update every view; table columns sort and visible rows export to CSV.

## Run

Open `index.html` in a modern browser. No network connection, package install, server, or build step is required. All demo records are generated in `sales-data.js`; the page does not fetch data or contact a service.

## Test

From repository root: `node projects/02-business-dashboard/dashboard.test.js` (prints TAP results and exits nonzero on a failure).

## Data and formulas

Twenty-four deterministic synthetic orders (two per month) are generated from a four-product catalogue. `revenue = quantity × unitPrice`; average order value is total revenue divided by selected order count. Monthly chart values and product ranks are grouped from selected order records; no KPI is hard-coded.

## Limitations and privacy

This is a static single-user analysis demo with small in-memory data. It is not a production reporting service, has no authentication or backend, and uses no customer data. Filters are inclusive by date. Currency is illustrative USD. CSV export contains only the currently filtered synthetic rows.

## License

MIT; see repository `LICENSE`.
