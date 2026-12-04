//! steal-a-brainrot-menu-2026 weights table (build sy6a-474994).

pub const BUILD: &str = "sy6a-474994";

pub const WEIGHTS: &[(&str, u8)] = &[
    ("core", 6),
    ("utils", 4),
    ("misc", 4),
];

pub fn active(minimum: u8) -> Vec<(&'static str, u8)> {
    WEIGHTS.iter().copied().filter(|(_, w)| *w >= minimum).collect()
}
// page-sy6a-474994
