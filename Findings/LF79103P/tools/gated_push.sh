#!/bin/sh
# Usage: gated_push.sh <BASE sha captured BEFORE the CI run> <commit to push>
# Pushes only if: commit's parent == BASE, the commit changes nothing outside Findings/LF79103P/{data/s0_*,tools/s0_*,
# tools/test_s0_resolver.py,S0_DESCRIPTOR_RESOLVER.md,CAMPAIGN.md,FLASH_DANGER_RANKING.md,
# LIVE_LOGGING_PROTOCOLS.md,tools/write_pipeline/{README,OBDX_PRO_QUALIFICATION,ECU_BENCH_WIRING}.md,
# tools/gen_open_questions.py,
# OPEN_QUESTIONS_PLAN.md,data/open_questions_appendix.csv,FAILSAFE_STATE_MACHINE.md,egr_timing_path.md,
# data/{danger_tiers,failsafe_protected_cells,keep_stock_cells,open_questions_items,open_questions_status}.csv,
# emu/specs/{egr_gate_selector,egrreq_multiplier_u03,egrvss_d17,egr_delete_protections,writer_gate_paths}.spec,
# tools/verify_findings.py,data/undocumented_calibration.csv,data/writer_hunts_crosscheck.tsv,
# data/writer_hunts_crosscheck_ranges.txt,data/writer_hunts_flow_agreement.csv,emu/README.md,
# tools/flow_reach.py,tools/test_flow_reach.py,data/failsafe_limp_caps_crosscheck.tsv,
# data/failsafe_limp_caps_crosscheck_ranges.txt,data/failsafe_limp_caps_flow_agreement.csv,
# emu/specs/failsafe_limp_caps.spec,data/failsafe_rail_targets_crosscheck.tsv,
# data/failsafe_rail_targets_crosscheck_ranges.txt,data/failsafe_rail_targets_flow_agreement.csv,
# emu/specs/failsafe_rail_targets.spec,data/failsafe_p0088_crosscheck.tsv,
# data/failsafe_p0088_crosscheck_ranges.txt,data/failsafe_p0088_flow_agreement.csv,
# emu/specs/failsafe_p0088.spec,data/revcut_reset_crosscheck.tsv,
# data/revcut_reset_crosscheck_ranges.txt,data/revcut_reset_flow_agreement.csv,
# emu/specs/revcut_reset.spec,data/start_type_consumers_crosscheck.tsv,
# data/start_type_consumers_crosscheck_ranges.txt,data/start_type_consumers_flow_agreement.csv,
# emu/specs/start_type_consumers.spec,data/start_type_producer_static_crosscheck.tsv,
# data/start_type_producer_static_crosscheck_ranges.txt,data/start_type_producer_static_flow_agreement.csv,
# emu/specs/start_type_producer_static.spec,data/dfc_ac_s2_crosscheck.tsv,
# data/dfc_ac_s2_crosscheck_ranges.txt,data/dfc_ac_s2_flow_agreement.csv,emu/specs/dfc_ac_s2.spec,
# data/cruise_sel_s2_crosscheck.tsv,data/cruise_sel_s2_crosscheck_ranges.txt,
# data/cruise_sel_s2_flow_agreement.csv,emu/specs/cruise_sel_s2.spec,tools/write_pipeline/verify_read.py,
# tools/write_pipeline/tests/test_verify_read.py,tools/write_pipeline/run_tests.sh,rcan_registers.md,
# data/rcan_mailbox_profiles.csv,data/rcan_mailbox_profiles_crosscheck.tsv,
# data/rcan_mailbox_profiles_crosscheck_ranges.txt,data/rcan_mailbox_profiles_flow_agreement.csv,
# emu/specs/rcan_mailbox_profiles.spec,LIVE_MEASUREMENT_PLAN.md} relative to BASE, and origin tip == BASE.
set -e
BASE=$1; C=$2
[ "$(git rev-parse "$C^")" = "$(git rev-parse "$BASE")" ] || { echo "parent != BASE"; exit 1; }
bad=$(git diff --name-only "$BASE" "$C" | grep -v -E '^Findings/LF79103P/(data/s0_|tools/s0_|tools/test_s0_resolver\.py$|S0_DESCRIPTOR_RESOLVER\.md$|CAMPAIGN\.md$|FLASH_DANGER_RANKING\.md$|LIVE_LOGGING_PROTOCOLS\.md$|tools/write_pipeline/(README|OBDX_PRO_QUALIFICATION|ECU_BENCH_WIRING)\.md$|tools/gen_open_questions\.py$|OPEN_QUESTIONS_PLAN\.md$|data/open_questions_appendix\.csv$|FAILSAFE_STATE_MACHINE\.md$|egr_timing_path\.md$|data/(danger_tiers|failsafe_protected_cells|keep_stock_cells|open_questions_items|open_questions_status)\.csv$|emu/specs/(egr_gate_selector|egrreq_multiplier_u03|egrvss_d17|egr_delete_protections|writer_gate_paths)\.spec$|tools/verify_findings\.py$|data/undocumented_calibration\.csv$|data/writer_hunts_crosscheck\.tsv$|data/writer_hunts_crosscheck_ranges\.txt$|data/writer_hunts_flow_agreement\.csv$|emu/README\.md$|tools/flow_reach\.py$|tools/test_flow_reach\.py$|data/failsafe_limp_caps_crosscheck\.tsv$|data/failsafe_limp_caps_crosscheck_ranges\.txt$|data/failsafe_limp_caps_flow_agreement\.csv$|emu/specs/failsafe_limp_caps\.spec$|data/failsafe_rail_targets_crosscheck\.tsv$|data/failsafe_rail_targets_crosscheck_ranges\.txt$|data/failsafe_rail_targets_flow_agreement\.csv$|emu/specs/failsafe_rail_targets\.spec$|data/failsafe_p0088_crosscheck\.tsv$|data/failsafe_p0088_crosscheck_ranges\.txt$|data/failsafe_p0088_flow_agreement\.csv$|emu/specs/failsafe_p0088\.spec$|data/revcut_reset_crosscheck\.tsv$|data/revcut_reset_crosscheck_ranges\.txt$|data/revcut_reset_flow_agreement\.csv$|emu/specs/revcut_reset\.spec$|data/start_type_consumers_crosscheck\.tsv$|data/start_type_consumers_crosscheck_ranges\.txt$|data/start_type_consumers_flow_agreement\.csv$|emu/specs/start_type_consumers\.spec$|data/start_type_producer_static_crosscheck\.tsv$|data/start_type_producer_static_crosscheck_ranges\.txt$|data/start_type_producer_static_flow_agreement\.csv$|emu/specs/start_type_producer_static\.spec$|data/dfc_ac_s2_crosscheck\.tsv$|data/dfc_ac_s2_crosscheck_ranges\.txt$|data/dfc_ac_s2_flow_agreement\.csv$|emu/specs/dfc_ac_s2\.spec$|data/cruise_sel_s2_crosscheck\.tsv$|data/cruise_sel_s2_crosscheck_ranges\.txt$|data/cruise_sel_s2_flow_agreement\.csv$|emu/specs/cruise_sel_s2\.spec$|tools/write_pipeline/verify_read\.py$|tools/write_pipeline/tests/test_verify_read\.py$|tools/write_pipeline/run_tests\.sh$|rcan_registers\.md$|data/rcan_mailbox_profiles\.csv$|data/rcan_mailbox_profiles_crosscheck\.tsv$|data/rcan_mailbox_profiles_crosscheck_ranges\.txt$|data/rcan_mailbox_profiles_flow_agreement\.csv$|emu/specs/rcan_mailbox_profiles\.spec$|LIVE_MEASUREMENT_PLAN\.md$)' || true)
[ -z "$bad" ] || { echo "touches files outside S0: $bad"; exit 1; }
git fetch -q origin
[ "$(git rev-parse origin/ecu-findings-lf79103p)" = "$(git rev-parse "$BASE")" ] || { echo "tip moved since BASE"; exit 1; }
git push origin "$C":refs/heads/ecu-findings-lf79103p
