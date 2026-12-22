/**
 * LIT DM02 pilot v0.1: read-only map-selection -> dialogue context.
 * No network, AI API, DB write, auto-execution or knowledge promotion.
 * Standalone ES module. Does not modify accepted Phase2 viewer.
 */
export const CONTEXT_SCHEMA = "lit.dialogue.context.v0.1";
const CELL_FIELDS = ["classification_valid","Major5","Small10","Fine15","Z01","Z03"];
const safeInteger = (v) => Number.isInteger(v) ? v : null;
const optionalString = (v) => typeof v === "string" && v.length <= 256 ? v : null;

export function contextFromCell(hit, options = {}) {
  if (!hit || !hit.attrs || !Number.isInteger(hit.row) || !Number.isInteger(hit.col)) {
    return { schema: CONTEXT_SCHEMA, selection: null, status: "no_valid_cell_selection" };
  }
  const a = hit.attrs;
  if (a.classification_valid !== 1) {
    return { schema: CONTEXT_SCHEMA, selection: null, status: "classification_invalid", grid: { row: hit.row, col: hit.col } };
  }
  const selectedAttributes = Object.fromEntries(CELL_FIELDS.map(k => [k, safeInteger(a[k])]));
  const lon = options.longitude, lat = options.latitude;
  const coordinate = Number.isFinite(lon) && Number.isFinite(lat) &&
    lon >= -180 && lon <= 180 && lat >= -90 && lat <= 90
    ? { longitude: lon, latitude: lat, crs: "EPSG:4326" } : null;
  return {
    schema: CONTEXT_SCHEMA,
    status: "selected",
    site_id: optionalString(options.site_id) ?? "fujisawa",
    classification_version: optionalString(options.classification_version) ?? null,
    grid: { row: hit.row, col: hit.col, grid_id: optionalString(options.grid_id) ?? null },
    selection: { type: "grid_cell", attributes: selectedAttributes, coordinate },
    scenario_ref: optionalString(options.scenario_ref),
    reference_year: safeInteger(options.reference_year),
    source_status: "viewer_selection_unverified_as_independent_ground_truth"
  };
}

export function prepareResearchNote(context, claim, evidenceRefs = []) {
  if (!context || context.status !== "selected") throw Error("Valid selected cell required");
  if (typeof claim !== "string" || !claim.trim() || claim.length > 4000) throw Error("Nonempty short claim required");
  if (!Array.isArray(evidenceRefs) || evidenceRefs.some(v => typeof v !== "string" || !v || v.length > 512)) throw Error("Invalid references");
  return {
    schema: "lit.knowledge.claim-draft.v0.1",
    claim: claim.trim(),
    context,
    evidence_refs: [...new Set(evidenceRefs)],
    review_status: "draft_unapproved",
    persist: false,
    requires_human_review: true
  };
}
