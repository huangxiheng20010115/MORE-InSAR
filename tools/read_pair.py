"""Unified package-relative reader; simulation and real candidates use one API."""
from pathlib import Path
import json,numpy as np

def read_pair(path):
 path=Path(path);m=json.loads((path/'metadata.json').read_text())
 arrays={k:np.load(path/(k+'.npy'),mmap_mode='r',allow_pickle=False) for k in ('master','slave','valid_mask')}
 return arrays,m

def aggregate(master,slave):
 a=np.asarray(master,dtype=np.complex128);b=np.asarray(slave,dtype=np.complex128)
 if a.ndim==2:a=a[None];b=b[None]
 return {'covariance_11':np.mean(np.abs(a)**2,axis=0),'covariance_22':np.mean(np.abs(b)**2,axis=0),'interferogram':np.mean(a*b.conj(),axis=0)}

if __name__=='__main__':
 import argparse
 p=argparse.ArgumentParser();p.add_argument('sample',type=Path);p.add_argument('--output',type=Path);args=p.parse_args()
 a,m=read_pair(args.sample);d=aggregate(a['master'],a['slave'])
 if args.output:np.savez(args.output,**d)
 print(json.dumps({'sample_id':m['sample_id'],'shape':list(a['master'].shape),'dtype':str(a['master'].dtype),'phase_ground_truth':m.get('ground_truth_available',m.get('canonical_id') is not None)}))
