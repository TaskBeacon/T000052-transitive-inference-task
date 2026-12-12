# CHANGELOG

## [v0.1.0-dev] - 2026-04-17

### Added

- Built a classic transitive inference task with a five-symbol Hiragana chain, repeat-until-criterion training, and a final mixed test block.
- Added deterministic block scheduling, QA/smoke profiles, and simulation responder support.
- Added reference artifacts, plot artifacts, and PsyFlow/TAPS metadata for publishing.

### Changed

- Refined the task-flow plot to keep the variant note compact and readable.
- Tightened the QA/sim profiles so they are shorter than the human schedule.

### Fixed

- Aligned the audit and runtime phase labels for training and test pair-display flows.


### 2026-12-12 audit

Instructions hide the ordered symbols. Score each attempt independently, counting missed trials as incorrect. Training repeats with fresh sides until all four pairs reach 80% or the third attempt ends. Short profiles run each block once (8 + 8 + 4 + 4 + 12). The formal trial_per_block value 42 is the rounded-up framework average. The actual minimum is 4 × 40 + 48. Final accuracy uses only the no-feedback test. Use subject_id, run_mode, block_id and trial_index to align exports.
