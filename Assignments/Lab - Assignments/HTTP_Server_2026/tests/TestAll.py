"""Public self-checks: connect to your running server; no grades are calculated."""
import argparse
import importlib
import json
from pathlib import Path
import unittest
from .BasicTest import SETTINGS, target

INTEGRATION_IDS = {'A04_malformed_preserves', 'A04_preserve_headers',
                   'A04_preserve_body', 'A04_preserve_disconnect'}


def load_suite(task=None):
    suite = unittest.TestSuite()
    for number in ([task] if task else [1, 2, 3, 4]):
        module = importlib.import_module(f'tests.TestTask{number}')
        suite.addTests(unittest.defaultTestLoader.loadTestsFromTestCase(getattr(module, f'TestTask{number}')))
    return suite


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--base-url', required=True)
    parser.add_argument('--data-dir', type=Path, default=Path('data'))
    parser.add_argument('--task', type=int, choices=[1, 2, 3, 4])
    parser.add_argument('--development-diagnostic', action='store_true', help='Task 1 only: explicitly defer /post integration')
    parser.add_argument('--timeout', type=float, default=3)
    args = parser.parse_args(argv)
    if args.development_diagnostic and args.task != 1:
        parser.error('--development-diagnostic requires --task 1')
    if args.timeout <= 0:
        parser.error('--timeout must be positive')
    root = args.data_dir.resolve()
    if not root.is_dir():
        parser.error('--data-dir must point to the supplied data directory')
    SETTINGS.update(base_url=args.base_url, data_dir=root, timeout=args.timeout, read_timeout=args.timeout)
    try:
        target()
    except ValueError as exc:
        parser.error(str(exc))
    suite = load_suite(args.task)
    planned = suite.countTestCases()
    deferred = []
    if args.development_diagnostic:
        deferred = sorted(INTEGRATION_IDS)
        suite = unittest.TestSuite(t for t in suite if t._testMethodName.removeprefix('test_') not in INTEGRATION_IDS)
        print('NOT_RUN: /post integration deferred by explicit development diagnostic: ' + ', '.join(deferred), flush=True)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    summary = {'suite': 'public_self_check', 'planned': planned, 'executed': result.testsRun,
               'passed': result.testsRun - len(result.failures) - len(result.errors) - len(result.skipped),
               'failed': len(result.failures), 'errors': len(result.errors), 'not_run': deferred,
               'scored': False, 'mode': 'development_diagnostic' if args.development_diagnostic else 'public'}
    print(json.dumps(summary, ensure_ascii=False))
    return 0 if result.wasSuccessful() else 1


if __name__ == '__main__':
    raise SystemExit(main())
