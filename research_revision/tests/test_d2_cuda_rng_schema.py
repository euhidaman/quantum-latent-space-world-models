"""Lightweight validation of saved checkpoint metadata; no model replay."""
import copy
from pathlib import Path
import sys
import unittest

import torch

ROOT = Path('/home/euhid/qiwm_nibi/research_revision')
sys.path.insert(0, str(ROOT / 'portfolio_v2/multiscale_memory'))
import checkpoint_validation as validation

CHECKPOINT = Path('/scratch/euhid/qiwm_nibi/runs/portfolio_multiscale_memory_v2_profile_20261023T093321Z_e932ba5d/q_tree_profile_checkpoint.pt')


class CudaRngSchemaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        assert not torch.cuda.is_available() and not torch.cuda.is_initialized()
        cls.checkpoint = torch.load(CHECKPOINT, map_location='cpu', weights_only=False)

    def validate(self, checkpoint, initial=None):
        return validation.validate(checkpoint, 'q_tree', 92101, .001, 7, initial)

    def test_saved_checkpoint_and_unchanged_initial_state_pass(self):
        self.assertTrue(self.validate(self.checkpoint, self.checkpoint))
        self.assertFalse(torch.cuda.is_initialized())

    def test_bad_cuda_metadata_rejected(self):
        original = self.checkpoint['cuda_rng'][0]
        bad_seed = original.clone()
        bad_seed[0] ^= 1
        bad_offset = original.clone()
        bad_offset[8] = 1
        cases = {
            'missing_device': [],
            'extra_device': [original, original],
            'short': [original[:8]],
            'oversized': [torch.cat([original, torch.zeros(101, dtype=torch.uint8)])],
            'wrong_rank': [original.reshape(2, 8)],
            'wrong_dtype': [original.to(torch.int64)],
            'wrong_seed': [bad_seed],
            'nonzero_offset': [bad_offset],
        }
        for name, state in cases.items():
            with self.subTest(case=name):
                changed = copy.deepcopy(self.checkpoint)
                changed['cuda_rng'] = state
                with self.assertRaises(AssertionError):
                    self.validate(changed)

    def test_original_numpy_cpu_rng_and_optimizer_guards_remain(self):
        for field in ['numpy_rng', 'torch_rng', 'optimizer', 'initial_rng']:
            with self.subTest(field=field):
                changed = copy.deepcopy(self.checkpoint)
                initial = None
                if field == 'numpy_rng':
                    changed[field]['state']['state'] += 1
                elif field == 'torch_rng':
                    changed[field] = changed[field].to(torch.int64)
                elif field == 'optimizer':
                    changed[field]['param_groups'][0]['lr'] = .003
                else:
                    initial = copy.deepcopy(self.checkpoint)
                    initial['cuda_rng'][0][0] ^= 1
                with self.assertRaises(AssertionError):
                    self.validate(changed, initial)


if __name__ == '__main__':
    unittest.main(verbosity=2)
