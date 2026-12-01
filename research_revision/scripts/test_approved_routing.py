"""No scheduler calls: exercise positive and fail-closed routing boundaries."""
import unittest
from approved_routing import approved_routes, validate_actual_route, validate_gpu_type


class RoutingTest(unittest.TestCase):
    def test_h100_subtype(self):
        validate_gpu_type(1, {'gres/gpu': '1', 'gres/gpu:h100': '1'})
        validate_gpu_type(0, {'cpu': '1'})
        for tres in ({'gres/gpu': '1'}, {'gres/gpu:h100_1g.10gb': '1'},
                     {'gres/gpu:a100': '1'}, {'gres/gpu:h100': '2'}):
            with self.subTest(tres=tres), self.assertRaises(ValueError):
                validate_gpu_type(1, tres)

    def test_allowed_routes(self):
        for kind, base in [('cpu', 'cpubase_bycore_b1'), ('gpu', 'gpubase_bygpu_b1')]:
            account = 'rrg-lajoiepy_' + kind
            backfill = kind + 'backfill'
            self.assertEqual(approved_routes(account, base), (base, backfill))
            for actual in (base, backfill, base+','+backfill, backfill+','+base):
                self.assertEqual(set(validate_actual_route(account, base, actual)), set(actual.split(',')))

    def test_reject_unapproved_actual(self):
        for actual in ('', 'gpubackfill,', 'cpubackfill', 'gpubase_bygpu_b2',
                       'gpubackfill,gpubackfill', 'gpubackfill,preempt', ' gpubackfill'):
            with self.subTest(actual=actual), self.assertRaises(ValueError):
                validate_actual_route('rrg-lajoiepy_gpu', 'gpubase_bygpu_b1', actual)

    def test_reject_authority_expansion(self):
        for account, base in [('rrg-lajoiepy_gpu', 'gpubackfill'),
                              ('rrg-lajoiepy_cpu', 'gpubase_bygpu_b1'),
                              ('def-lajoiepy_gpu', 'gpubase_bygpu_b1')]:
            with self.subTest(account=account, base=base), self.assertRaises(ValueError):
                approved_routes(account, base)


if __name__ == '__main__':
    unittest.main()
