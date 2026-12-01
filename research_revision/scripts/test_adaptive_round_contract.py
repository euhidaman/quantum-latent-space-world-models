import copy,json
from adaptive_round_contract import validate_round
from test_adaptive_coordinator import base,req,add
from adaptive_coordinator import admission

def fixture():
 l=base();l['milestones']['adaptive_round1_v1']={'ceilings':{'gpu_hours':1,'cpu_core_hours':1},'existing_job_ids_excluded':[]}
 ref={'path':'/mock/report.json','sha256':'a'*64}
 l['adaptive_programme']={'maximum_rounds':3,'head_status':'audited_accepted','head_acceptance':{'verdict':'ACCEPT','review_path':'/mock/review.json','review_sha256':'b'*64,'reports':[ref]},'rounds':[{'number':1,'milestone':'adaptive_round1_v1','state':'frozen','hypothesis':'fixed budget','protocol_sha256':'c'*64,'prerequisite_reports':[ref],'permitted_tasks':['recorded','blind','audit']}]}
 m={'round_number':1,'protocol_sha256':'c'*64,'gate_reports':[ref],'task':'recorded'}
 return l,m

def main():
 l,m=fixture();validate_round(l,'adaptive_round1_v1',m);admission(l,req(),'adaptive_round1_v1','unique')
 cases=[]
 def rejected(l,m):
  try:validate_round(l,'adaptive_round1_v1',m)
  except (AssertionError,KeyError):return
  raise AssertionError('unsafe round accepted')
 for mode in ('missinghead','unacceptedhead','missingreview','missinggate','wrongprotocol','wrongtask','duplicate_tasklist','duplicate_round','fourthround','wrongnumber','duplicate_submission','out_of_order'):
  l,m=fixture();r=l['adaptive_programme']['rounds'][0]
  if mode=='missinghead':l['adaptive_programme']['head_status']='pending'
  elif mode=='unacceptedhead':l['adaptive_programme']['head_acceptance']['verdict']='BLOCK'
  elif mode=='missingreview':l['adaptive_programme']['head_acceptance']['review_sha256']=''
  elif mode=='missinggate':m['gate_reports']=[]
  elif mode=='wrongprotocol':m['protocol_sha256']='wrong'
  elif mode=='wrongtask':m['task']='unregistered_retry'
  elif mode=='duplicate_tasklist':r['permitted_tasks'].append('recorded')
  elif mode=='duplicate_round':l['adaptive_programme']['rounds'].append(copy.deepcopy(r))
  elif mode=='fourthround':l['adaptive_programme']['rounds']*=4
  elif mode=='wrongnumber':m['round_number']=2
  elif mode=='duplicate_submission':l['jobs']=[{'milestone':'adaptive_round1_v1','task':'recorded','status':'accounted'}]
  elif mode=='out_of_order':l['adaptive_programme']['rounds'].append({**r,'number':2,'milestone':'adaptive_round2_v1'})
  rejected(l,m);cases.append(mode)
 print(json.dumps({'status':'passed','rejected_cases':cases,'valid_first_round_admitted':True}))
if __name__=='__main__':main()
