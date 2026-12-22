"""Small declaration checks, not a QX parser, kernel or optimization emulator."""
from collections import defaultdict
import fnmatch
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


def native_rows(paths):
    rows = []
    for path in paths:
        for line in (ROOT / path).read_text().splitlines():
            if not line.strip() or line.lstrip().startswith(('#', ';', '//')):
                continue
            fields = [field.strip() for field in line.split(',')]
            if len(fields) != 3:
                raise AssertionError('Expected three native fields: ' + path)
            rows.append((path, *fields))
    return rows


def exact_policy_conflicts(rows):
    """Deterministic exact (type, value) conflicts, allowing same-policy repeats."""
    grouped = defaultdict(list)
    for row in rows:
        # An identical occurrence adds no new policy or owner, even on an allowed conflict.
        if row not in grouped[row[1:3]]:
            grouped[row[1:3]].append(row)
    return {key: grouped[key] for key in sorted(grouped)
            if len({row[3] for row in grouped[key]}) > 1}


def validate_exact_conflicts(rows, exceptions):
    expected = {(item['rule_type'], item['value']): [tuple(row) for row in item['ordered_matches']]
                for item in exceptions}
    if len(expected) != len(exceptions):
        raise AssertionError('Duplicate exact-conflict allowlist key')
    actual = exact_policy_conflicts(rows)
    if actual != expected:
        raise AssertionError(f'Exact-policy conflicts differ from allowlist: {actual!r} != {expected!r}')


def domain_matches(row, domain):
    """Only four declared host condition types; no IP/ASN/UA or kernel priorities."""
    _, kind, value, _ = row
    if kind == 'host':
        return domain == value
    if kind == 'host-suffix':
        return domain == value or domain.endswith('.' + value)
    if kind == 'host-keyword':
        return value in domain
    if kind == 'host-wildcard':
        return fnmatch.fnmatchcase(domain, value)
    return False


class RoutingRegressionChecks(unittest.TestCase):
    def setUp(self):
        self.meta = json.loads((ROOT / 'metadata/routing-exceptions.json').read_text())
        self.services = json.loads((ROOT / 'metadata/service-snapshots.json').read_text())
        self.rows = native_rows(self.meta['resource_order'])

    def test_canonical_services_personal_and_media_are_all_in_scope(self):
        expected = ['rules/personal.list', 'rules/media-extra.list']
        expected += [group['path'] for group in self.services['groups']]
        self.assertEqual(self.meta['resource_order'], expected)
        self.assertEqual(len(self.rows), 257)
        self.assertNotIn('rules/services-apps.list', expected)  # Alternate entry, not an extra resource.
        self.assertTrue(all(item['reason'] for item in self.meta['exact_conflicts'] + self.meta['domain_cases']))

    def test_exact_different_policy_duplicates_require_complete_ordered_allowlist(self):
        validate_exact_conflicts(self.rows, self.meta['exact_conflicts'])

    def test_unregistered_conflict_in_any_scoped_file_fails(self):
        # In-memory mutation only; every scoped file must participate in the detector.
        for path in self.meta['resource_order']:
            with self.subTest(path=path):
                other = 'rules/media-extra.list' if path != 'rules/media-extra.list' else 'rules/personal.list'
                mutated = self.rows + [(path, 'host', 'regression.example', 'AI'),
                                       (other, 'host', 'regression.example', 'direct')]
                with self.assertRaisesRegex(AssertionError, 'Exact-policy conflicts differ'):
                    validate_exact_conflicts(mutated, self.meta['exact_conflicts'])

    def test_same_policy_duplicates_are_not_conflicts(self):
        validate_exact_conflicts(self.rows + self.rows, self.meta['exact_conflicts'])
        for path in self.meta['resource_order']:
            with self.subTest(path=path):
                mutated = self.rows + [(path, 'host', 'same-policy.example', 'AI'),
                                       ('rules/personal.list', 'host', 'same-policy.example', 'AI')]
                validate_exact_conflicts(mutated, self.meta['exact_conflicts'])

    def test_allowlisted_conflict_does_not_allow_an_extra_policy(self):
        mutated = self.rows + [('rules/services-github.list', 'host-suffix', 'grok.com', 'GitHub')]
        with self.assertRaises(AssertionError):
            validate_exact_conflicts(mutated, self.meta['exact_conflicts'])

    def test_intentional_domain_overlaps_keep_declared_match_order(self):
        for case in self.meta['domain_cases']:
            with self.subTest(domain=case['domain']):
                actual = [row for row in self.rows if domain_matches(row, case['domain'])]
                self.assertEqual(actual, [tuple(row) for row in case['ordered_matches']])
                self.assertEqual(actual[0][3] if actual else None, case['expected_policy'])

    def test_wrong_resource_order_or_removed_exception_is_detected(self):
        # Prove these fixtures are order-sensitive without changing committed files.
        for domain, rows in (
            ('grok.com', list(reversed(self.rows))),
            ('api.snssdk.com', list(reversed(self.rows))),
            ('grok.x.com', [row for row in self.rows if row[2] != 'grok.x.com']),
        ):
            with self.subTest(domain=domain):
                case = next(case for case in self.meta['domain_cases'] if case['domain'] == domain)
                actual = [row for row in rows if domain_matches(row, domain)]
                self.assertNotEqual(actual, [tuple(row) for row in case['ordered_matches']])
                self.assertNotEqual(actual[0][3], case['expected_policy'])


if __name__ == '__main__':
    unittest.main()
