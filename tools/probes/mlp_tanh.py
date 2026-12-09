"""Official Megatron MLP forward/backward/update and checkpoint continuation."""
import argparse,contextlib,datetime,hashlib,json,os,sys,traceback
from pathlib import Path
import numpy as np
from functools import partial
p=argparse.ArgumentParser();p.add_argument('--runtime',required=True);p.add_argument('--device',required=True);p.add_argument('--repo',type=Path,required=True);p.add_argument('--upstream',type=Path,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();a.output.mkdir(parents=True,exist_ok=True)
result={'runtime':a.runtime,'device':a.device,'status':'running','framework_base':'b5e88da1d1f664c714e2feb7924cae15ad402ddb','upstream':'a845aa7e12b3a117e24c2352b9e3e60bad2e3a17','scenario':'official local MLP TP1, explicit tanh GELU, three momentum SGD steps, save/restore continuation; no auxiliary Gloo groups'}
trace={}
try:
 sys.path.insert(0,str(a.repo/'compat/tests/torch'));from _ecosystem_runner import _import_torch,_select_device,_configure_tf32
 torch=_import_torch(a.runtime)
 physical=int(os.environ.get("JITTOR_TEST_NPU_DEVICE","0"));selected_device=("npu:"+str(physical)) if a.device=="npu" else a.device
 with contextlib.ExitStack() as stack:
  _select_device(torch,a.runtime,a.device,policy_stack=stack);result['precision']=_configure_tf32(torch,a.device)
  if a.runtime=='jittor':
   import jittor as jt
   if a.device=="npu":jt.set_device(physical)
   from jittor._runtime import forbid_backend_fallbacks
   stack.enter_context(forbid_backend_fallbacks());before=jt.core.backend_fallback_count()
  elif a.device=='npu':
   import torch_npu
   torch.npu.set_device(physical)
  if a.device=='npu':
   if a.runtime=='torch':
    result['npu_precision_before']={'matmul_hf32':bool(torch.npu.matmul.allow_hf32),'conv_hf32':bool(torch.npu.conv.allow_hf32)}
    torch.npu.matmul.allow_hf32=False
    torch.npu.conv.allow_hf32=False
    torch.npu.set_option({'ACL_PRECISION_MODE':'must_keep_origin_dtype'})
    result['npu_precision_after']={'matmul_hf32':bool(torch.npu.matmul.allow_hf32),'conv_hf32':bool(torch.npu.conv.allow_hf32),'mode':'must_keep_origin_dtype'}
   else:
    result['npu_precision_before']={'acl_allow_hf32':bool(jt.flags.acl_allow_hf32)}
    jt.flags.acl_allow_hf32=False
    result['npu_precision_after']={'acl_allow_hf32':bool(jt.flags.acl_allow_hf32)}
  sys.path.insert(0,str(a.upstream))
  from megatron.core import parallel_state
  from megatron.core.transformer.transformer_config import TransformerConfig
  from megatron.core.models.gpt.gpt_layer_specs import get_mlp_module_spec
  from megatron.core.transformer.spec_utils import build_module
  port=43000+int(os.environ.get('SLURM_JOB_ID','0'))%10000
  torch.distributed.init_process_group(backend='hccl' if a.device=='npu' else 'nccl',init_method='tcp://127.0.0.1:'+str(port),rank=0,world_size=1,timeout=datetime.timedelta(seconds=90))
  parallel_state.initialize_model_parallel(tensor_model_parallel_size=1,pipeline_model_parallel_size=1,create_gloo_process_groups=False)
  cfg=TransformerConfig(num_layers=1,hidden_size=16,num_attention_heads=2,ffn_hidden_size=32,use_cpu_initialization=True,gradient_accumulation_fusion=False,activation_func=partial(torch.nn.functional.gelu,approximate="tanh"),bias_activation_fusion=False,hidden_dropout=0.,attention_dropout=0.,params_dtype=torch.float32)
  def create():
   model=build_module(get_mlp_module_spec(use_te=False),config=cfg).to(selected_device)
   optimizer=torch.optim.SGD(model.parameters(),lr=.05,momentum=.9)
   return model,optimizer
  model,opt=create();initial={}
  if a.device=="npu":
   assert all(p.device.index==physical for p in model.parameters()),"model outside allocated NPU"
   result["logical_npu"]=physical
   result["allocated_npu_ids"]=os.environ.get("ASCEND_RT_VISIBLE_DEVICES")
  with torch.no_grad():
   for name,param in model.named_parameters():
    offset=int(hashlib.sha256(name.encode()).hexdigest()[:6],16)%13
    data=((np.arange(param.numel(),dtype=np.int64)+offset)%13-6).astype(np.float32)/32.
    param.copy_(torch.tensor(data.reshape(tuple(param.shape)),device=selected_device))
    initial[name]=data.reshape(tuple(param.shape)).copy()
  def step(module,optimizer,index,label):
   optimizer.zero_grad(set_to_none=True)
   raw=((np.arange(128,dtype=np.int64)+index)%29-14).astype(np.float32).reshape(4,2,16)/16.
   target=((np.arange(128,dtype=np.int64)+2*index)%17-8).astype(np.float32).reshape(4,2,16)/16.
   x=torch.tensor(raw,device=selected_device,requires_grad=True);y=torch.tensor(target,device=selected_device)
   out,bias=module(x)
   if bias is not None:out=out+bias
   assert out.device.type==a.device and tuple(out.shape)==(4,2,16)
   loss=(out-y).square().mean();loss.backward()
   trace[label+'/output']=out.detach().cpu().numpy().copy();trace[label+'/input_grad']=x.grad.detach().cpu().numpy().copy();trace[label+'/loss']=loss.detach().cpu().numpy().copy()
   for name,param in module.named_parameters():
    assert param.grad is not None,name;assert param.grad.device.type==a.device
    trace[label+'/gradient/'+name]=param.grad.detach().cpu().numpy().copy()
   optimizer.step()
   if a.runtime=='jittor':jt.sync_all(True)
   elif a.device=='npu':torch.npu.synchronize()
   else:torch.cuda.synchronize()
   for name,param in module.named_parameters():trace[label+'/parameter/'+name]=param.detach().cpu().numpy().copy()
   return float(loss.detach().cpu().item())
  losses=[step(model,opt,0,'step0'),step(model,opt,1,'step1')]
  checkpoint=a.output/(a.runtime+'-mlp-checkpoint.pt')
  torch.save({'model':model.state_dict(),'optimizer':opt.state_dict()},checkpoint)
  restored,restored_opt=create();state=torch.load(checkpoint,map_location='cpu',weights_only=False)
  restored.load_state_dict(state['model']);restored_opt.load_state_dict(state['optimizer'])
  losses.append(step(model,opt,2,'step2'));restored_loss=step(restored,restored_opt,2,'restored-step2')
  restore_max=0.
  for name,param in model.named_parameters():
   final=param.detach().cpu().numpy();other=dict(restored.named_parameters())[name].detach().cpu().numpy()
   restore_max=max(restore_max,float(np.max(np.abs(final-other))))
   assert np.allclose(final,other,atol=1e-6,rtol=1e-6),(name,restore_max)
   assert not np.array_equal(final,initial[name]),'parameter tensor did not update: '+name
  assert abs(losses[-1]-restored_loss)<1e-6
  np.savez_compressed(a.output/(a.runtime+'-mlp-trace.npz'),**trace)
  result.update(status='passed',losses=losses,restore_max_abs=restore_max,trace_fields=len(trace),parameter_tensors=len(initial))
  if a.runtime=='jittor':
   result['fallback_count']=jt.core.backend_fallback_count()-before;assert result['fallback_count']==0
  parallel_state.destroy_model_parallel();torch.distributed.destroy_process_group()
except Exception as e:
 result.update(status='failed',error_type=type(e).__name__,error=str(e),traceback=traceback.format_exc());traceback.print_exc()
finally:
 (a.output/(a.runtime+'-mlp-summary.json')).write_text(json.dumps(result,indent=2)+'\n');print('MLP_RESULT',json.dumps(result),flush=True)


sys.exit(0 if result.get("status") == "passed" else 1)
