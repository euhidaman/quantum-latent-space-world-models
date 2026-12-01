import copy
import unittest
from budget_scopes import refresh_totals, check_reservation

class BudgetTests(unittest.TestCase):
    def fixture(self):
        return {'ceilings':{'gpu_hours':4.,'cpu_core_hours':12.},'jobs':[{'job_id':'old','status':'accounted','actual_gpu_hours':.1,'actual_cpu_core_hours':.2}],
                'milestones':{'core_profile_v1':{'ceilings':{'gpu_hours':.25,'cpu_core_hours':.55},'existing_job_ids_excluded':['old']}}}
    def test_historical_exclusion(self):
        l=refresh_totals(self.fixture());self.assertEqual(l['totals']['gpu_hours']['spent'],.1);self.assertEqual(l['milestones']['core_profile_v1']['totals']['gpu_hours']['spent'],0)
    def test_failure_and_queue_count(self):
        l=self.fixture();l['jobs'] += [{'job_id':'fail','milestone':'core_profile_v1','status':'accounted','scheduler_state':'FAILED','actual_gpu_hours':.1,'actual_cpu_core_hours':.2}, {'job_id':'queue','milestone':'core_profile_v1','status':'submitted','reserved_gpu_hours':.1,'reserved_cpu_core_hours':.2}]
        check_reservation(l,{'gpu_hours':.05,'cpu_core_hours':.15},'core_profile_v1')
        for r in ('gpu_hours','cpu_core_hours'):
            req={'gpu_hours':0,'cpu_core_hours':0};req[r]=.051 if r=='gpu_hours' else .151
            with self.assertRaises(ValueError):check_reservation(l,req,'core_profile_v1')
    def test_global_cap(self):
        l=self.fixture();l['jobs'][0]['actual_cpu_core_hours']=11.99
        with self.assertRaises(ValueError):check_reservation(l,{'gpu_hours':0,'cpu_core_hours':.05},'core_profile_v1')
    def test_unknown_and_missing(self):
        l=self.fixture()
        with self.assertRaises(ValueError):check_reservation(l,{'gpu_hours':0,'cpu_core_hours':0},'unknown')
        l['jobs'].append({'job_id':'new','status':'submitted','reserved_gpu_hours':0,'reserved_cpu_core_hours':.05})
        with self.assertRaises(ValueError):refresh_totals(l)
        l=self.fixture();del l['jobs'][0]['actual_cpu_core_hours']
        with self.assertRaises(KeyError):refresh_totals(l)
    def test_invalid(self):
        for value in (-1,float('nan'),float('inf'),None):
            l=self.fixture();l['jobs'][0]['actual_gpu_hours']=value
            with self.assertRaises(ValueError):refresh_totals(l)
if __name__=='__main__':unittest.main()
