import os
from pathlib import Path
import subprocess
import tempfile

GATE = Path(__file__).with_name('gated_push.sh')
with tempfile.TemporaryDirectory(prefix='wrx-gate-test-') as tmp:
    root = Path(tmp)
    git = root / 'git'
    git.write_text('''#!/bin/sh
case "$1" in
  rev-parse)
    case "$2" in
      'C^') printf '%s\\n' "$TEST_PARENT" ;;
      BASE) echo BASE ;;
      origin/ecu-findings-lf79103p) printf '%s\\n' "$TEST_TIP" ;;
      *) exit 90 ;;
    esac ;;
  diff) printf '%s\\n' "$TEST_FILES" ;;
  fetch) exit 0 ;;
  push) echo mocked-push >> "$TEST_PUSH_LOG" ;;
  *) exit 91 ;;
esac
''')
    git.chmod(0o755)
    prefix = 'Findings/LF79103P/'
    cases = [
        ('danger doc', ['FLASH_DANGER_RANKING.md'], True, 'BASE', 'BASE'),
        ('logging doc', ['LIVE_LOGGING_PROTOCOLS.md'], True, 'BASE', 'BASE'),
        ('canonical flash validation commit', ['CAMPAIGN.md', 'FLASH_DANGER_RANKING.md', 'LIVE_LOGGING_PROTOCOLS.md'], True, 'BASE', 'BASE'),
        ('OBDX qualification document', ['tools/write_pipeline/OBDX_PRO_QUALIFICATION.md'], True, 'BASE', 'BASE'),
        ('OBDX qualification commit', ['tools/write_pipeline/OBDX_PRO_QUALIFICATION.md', 'tools/write_pipeline/README.md'], True, 'BASE', 'BASE'),
        ('qualification suffix', ['tools/write_pipeline/OBDX_PRO_QUALIFICATION.md.bak'], False, 'BASE', 'BASE'),
        ('qualification parent mismatch', ['tools/write_pipeline/OBDX_PRO_QUALIFICATION.md'], False, 'OTHER', 'BASE'),
        ('qualification tip moved', ['tools/write_pipeline/OBDX_PRO_QUALIFICATION.md'], False, 'BASE', 'OTHER'),
        ('write pipeline README', ['tools/write_pipeline/README.md'], True, 'BASE', 'BASE'),
        ('question generator', ['tools/gen_open_questions.py'], True, 'BASE', 'BASE'),
        ('question plan', ['OPEN_QUESTIONS_PLAN.md'], True, 'BASE', 'BASE'),
        ('question appendix', ['data/open_questions_appendix.csv'], True, 'BASE', 'BASE'),
        ('OBDX Pro doc sweep', ['FLASH_DANGER_RANKING.md', 'LIVE_LOGGING_PROTOCOLS.md', 'OPEN_QUESTIONS_PLAN.md', 'data/open_questions_appendix.csv', 'tools/gen_open_questions.py', 'tools/write_pipeline/README.md'], True, 'BASE', 'BASE'),
        ('existing S0 files', ['data/s0_verdicts.csv', 'tools/s0_ci.sh', 'tools/test_s0_resolver.py', 'S0_DESCRIPTOR_RESOLVER.md', 'CAMPAIGN.md'], True, 'BASE', 'BASE'),
        ('unapproved pipeline code', ['tools/write_pipeline/pipeline.py'], False, 'BASE', 'BASE'),
        ('unapproved generator', ['tools/gen_other.py'], False, 'BASE', 'BASE'),
        ('generator suffix', ['tools/gen_open_questions.py.bak'], False, 'BASE', 'BASE'),
        ('appendix suffix', ['data/open_questions_appendix.csv.bak'], False, 'BASE', 'BASE'),
        ('README suffix', ['tools/write_pipeline/README.md.bak'], False, 'BASE', 'BASE'),
        ('plan suffix', ['OPEN_QUESTIONS_PLAN.md.bak'], False, 'BASE', 'BASE'),
        ('new docs parent mismatch', ['OPEN_QUESTIONS_PLAN.md'], False, 'OTHER', 'BASE'),
        ('new docs tip moved', ['tools/gen_open_questions.py'], False, 'BASE', 'OTHER'),
        ('unrelated file', ['emu/UNAPPROVED.md'], False, 'BASE', 'BASE'),
        ('danger suffix', ['FLASH_DANGER_RANKING.md.bak'], False, 'BASE', 'BASE'),
        ('logging suffix', ['LIVE_LOGGING_PROTOCOLS.md.bak'], False, 'BASE', 'BASE'),
        ('parent mismatch', ['CAMPAIGN.md'], False, 'OTHER', 'BASE'),
        ('tip moved', ['CAMPAIGN.md'], False, 'BASE', 'OTHER'),
    ]
    failsafe_paths = [
        'FAILSAFE_STATE_MACHINE.md',
        'data/danger_tiers.csv', 'data/failsafe_protected_cells.csv',
        'data/keep_stock_cells.csv', 'data/open_questions_items.csv',
        'data/open_questions_status.csv', 'egr_timing_path.md',
        'emu/specs/egr_gate_selector.spec', 'emu/specs/egrreq_multiplier_u03.spec',
        'emu/specs/egrvss_d17.spec', 'tools/verify_findings.py',
    ]
    for path in failsafe_paths:
        cases.append(('failsafe ' + path, [path], True, 'BASE', 'BASE'))
        cases.append(('reject suffix ' + path, [path + '.bak'], False, 'BASE', 'BASE'))
    integration_paths = [
        'emu/specs/egr_delete_protections.spec',
        'data/undocumented_calibration.csv',
        'data/writer_hunts_crosscheck.tsv',
        'data/writer_hunts_crosscheck_ranges.txt',
        'data/writer_hunts_flow_agreement.csv',
        'emu/README.md', 'emu/specs/writer_gate_paths.spec',
        'tools/flow_reach.py', 'tools/test_flow_reach.py',
        'data/failsafe_limp_caps_crosscheck.tsv',
        'data/failsafe_limp_caps_crosscheck_ranges.txt',
        'data/failsafe_limp_caps_flow_agreement.csv',
        'emu/specs/failsafe_limp_caps.spec',
        'data/failsafe_rail_targets_crosscheck.tsv',
        'data/failsafe_rail_targets_crosscheck_ranges.txt',
        'data/failsafe_rail_targets_flow_agreement.csv',
        'emu/specs/failsafe_rail_targets.spec',
        'data/failsafe_p0088_crosscheck.tsv',
        'data/failsafe_p0088_crosscheck_ranges.txt',
        'data/failsafe_p0088_flow_agreement.csv',
        'emu/specs/failsafe_p0088.spec',
        'data/revcut_reset_crosscheck.tsv',
        'data/revcut_reset_crosscheck_ranges.txt',
        'data/revcut_reset_flow_agreement.csv',
        'emu/specs/revcut_reset.spec',
        'data/start_type_consumers_crosscheck.tsv',
        'data/start_type_consumers_crosscheck_ranges.txt',
        'data/start_type_consumers_flow_agreement.csv',
        'emu/specs/start_type_consumers.spec',
        'data/start_type_producer_static_crosscheck.tsv',
        'data/start_type_producer_static_crosscheck_ranges.txt',
        'data/start_type_producer_static_flow_agreement.csv',
        'emu/specs/start_type_producer_static.spec',
        'tools/write_pipeline/ECU_BENCH_WIRING.md',
        'data/dfc_ac_s2_crosscheck.tsv',
        'data/dfc_ac_s2_crosscheck_ranges.txt',
        'data/dfc_ac_s2_flow_agreement.csv',
        'emu/specs/dfc_ac_s2.spec',
        'data/cruise_sel_s2_crosscheck.tsv',
        'data/cruise_sel_s2_crosscheck_ranges.txt',
        'data/cruise_sel_s2_flow_agreement.csv',
        'emu/specs/cruise_sel_s2.spec',
        'tools/write_pipeline/verify_read.py',
        'tools/write_pipeline/tests/test_verify_read.py',
        'tools/write_pipeline/run_tests.sh',
        'rcan_registers.md',
        'data/rcan_mailbox_profiles.csv',
        'data/rcan_mailbox_profiles_crosscheck.tsv',
        'data/rcan_mailbox_profiles_crosscheck_ranges.txt',
        'data/rcan_mailbox_profiles_flow_agreement.csv',
        'emu/specs/rcan_mailbox_profiles.spec',
        'LIVE_MEASUREMENT_PLAN.md',
    ]
    for path in integration_paths:
        cases.extend([
            ('approved integration ' + path, [path], True, 'BASE', 'BASE'),
            ('integration suffix ' + path, [path + '.bak'], False, 'BASE', 'BASE'),
            ('integration parent mismatch ' + path, [path], False, 'OTHER', 'BASE'),
            ('integration tip moved ' + path, [path], False, 'BASE', 'OTHER'),
        ])
    cases.append(('mixed unapproved file', integration_paths + ['tools/write_pipeline/pipeline.py'], False, 'BASE', 'BASE'))
    cases.append(('bench guide and index links', ['tools/write_pipeline/ECU_BENCH_WIRING.md', 'tools/write_pipeline/README.md', 'tools/write_pipeline/OBDX_PRO_QUALIFICATION.md', 'CAMPAIGN.md'], True, 'BASE', 'BASE'))
    for commit in ['8e74893', '337a0ac', 'ed512c5', '405659d', 'b229829', '7142126', '5f99188', '6b360a2', 'a357d2b', 'b9f86dd', 'feb6fb2', 'ec92d1a', '5cee064', '0c68d81', '6af26b0', 'dfd9fbb', '09d7515', 'c9edc7d', '8471f08', '18661ee', '01d37a1', '8028564', '152a870']:
        changed = subprocess.check_output(['git', 'diff', '--name-only', commit + '^', commit], text=True).splitlines()
        assert changed and all(p.startswith(prefix) for p in changed)
        cases.append(('actual commit ' + commit, [p.removeprefix(prefix) for p in changed], True, 'BASE', 'BASE'))
    cases.extend([
        ('unapproved spec', ['emu/specs/unapproved.spec'], False, 'BASE', 'BASE'),
        ('unapproved limp-cap artifact', ['data/failsafe_limp_caps_unapproved.csv'], False, 'BASE', 'BASE'),
        ('unapproved rail-target artifact', ['data/failsafe_rail_targets_unapproved.csv'], False, 'BASE', 'BASE'),
        ('unapproved P0088 artifact', ['data/failsafe_p0088_unapproved.csv'], False, 'BASE', 'BASE'),
        ('unapproved REVCUT artifact', ['data/revcut_reset_unapproved.csv'], False, 'BASE', 'BASE'),
        ('unapproved START artifact', ['data/start_type_consumers_unapproved.csv'], False, 'BASE', 'BASE'),
        ('unapproved START producer artifact', ['data/start_type_producer_static_unapproved.csv'], False, 'BASE', 'BASE'),
        ('unapproved DFC artifact', ['data/dfc_ac_s2_unapproved.csv'], False, 'BASE', 'BASE'),
        ('unapproved CRUISE artifact', ['data/cruise_sel_s2_unapproved.csv'], False, 'BASE', 'BASE'),
        ('unapproved transport tool', ['tools/write_pipeline/verify_write.py'], False, 'BASE', 'BASE'),
        ('unapproved RCAN artifact', ['data/rcan_mailbox_profiles_unapproved.csv'], False, 'BASE', 'BASE'),
        ('unapproved protection CSV', ['data/other_cells.csv'], False, 'BASE', 'BASE'),
        ('unapproved test code', ['tools/unapproved.py'], False, 'BASE', 'BASE'),
        ('failsafe parent mismatch', ['data/keep_stock_cells.csv'], False, 'OTHER', 'BASE'),
        ('failsafe tip moved', ['emu/specs/egrvss_d17.spec'], False, 'BASE', 'OTHER'),
    ])
    failures = 0
    for name, files, allowed, parent, tip in cases:
        log = root / 'push.log'
        log.unlink(missing_ok=True)
        env = dict(os.environ, PATH=str(root) + os.pathsep + os.environ['PATH'], TEST_FILES='\n'.join(prefix + f for f in files), TEST_PARENT=parent, TEST_TIP=tip, TEST_PUSH_LOG=str(log))
        result = subprocess.run(['sh', str(GATE), 'BASE', 'C'], env=env, capture_output=True, text=True)
        passed = (result.returncode == 0) == allowed and log.exists() == allowed
        print(('PASS ' if passed else 'FAIL ') + name)
        if not passed:
            print(result.stdout.strip() or result.stderr.strip())
            failures += 1
    print(f'{failures} failure(s); all Git calls mocked, no real pushes')
    raise SystemExit(bool(failures))
