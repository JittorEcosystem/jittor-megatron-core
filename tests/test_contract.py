"""Controlled library modules with the real pinned compatibility patch ledger."""
import importlib,importlib.util,json,os,subprocess,sys,tempfile,types,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

class Contracts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        source=Path(os.environ["JITTOR_COMPAT_SOURCE"])
        root=types.ModuleType("jittor");root.__path__=[];root.__version__="2.0.2"
        compat=types.ModuleType("jittor.compat");compat.__path__=[str(source)]
        frontend=types.ModuleType("jittor.compat.torch");frontend.__path__=[]
        state=types.ModuleType("jittor.compat.torch.tensor_state");state._clear_resolution_caches=lambda:None
        sys.modules.update({"jittor":root,"jittor.compat":compat,"jittor.compat.torch":frontend,"jittor.compat.torch.tensor_state":state})
        cls.patcher=importlib.import_module("jittor.compat.module_patcher")
        cls.adapter=importlib.import_module("jittor_megatron_core.adapter")
        cls.errors=importlib.import_module("jittor_megatron_core._guards")
    def setUp(self):
        self.patcher._REGISTRY.clear()
    def module(self,version):
        m=types.ModuleType("megatron.core");m.__version__=version;return m
    def test_import_has_no_runtime_or_patch_side_effects(self):
        code="import sys;before=set(sys.modules);import jittor_megatron_core;import jittor_megatron_core.bootstrap;assert not any(n in sys.modules for n in ('jittor','torch','megatron'));assert jittor_megatron_core.__all__==['register']"
        subprocess.run([sys.executable,"-c",code],cwd=ROOT,check=True)
    def test_registration_is_exact_and_idempotent(self):
        self.adapter.register(self.patcher.register_module_patch);self.adapter.register(self.patcher.register_module_patch)
        registered=self.patcher.registered_module_patches()
        self.assertEqual(set(registered),{"megatron.core"});self.assertEqual(len(registered["megatron.core"]),1)
        self.assertTrue(registered["megatron.core"][0]._jittor_required_patch)
    def test_admitted_version_is_unchanged(self):
        self.adapter.register(self.patcher.register_module_patch);m=self.module("0.12.1");before=dict(vars(m))
        report=self.patcher._apply_module_patches(m)
        self.assertEqual(report[0].status,"unchanged");self.assertEqual(vars(m),before)
    def test_framework_version_mismatch_is_rejected(self):
        runtime=sys.modules["jittor"];old=runtime.__version__
        try:
            runtime.__version__="2.1.0"
            with self.assertRaises(self.errors.UnsupportedAdapterVersion):self.adapter._guard_core(self.module("0.12.1"))
        finally:runtime.__version__=old
    def test_native_torch_before_activation_is_rejected(self):
        from jittor_megatron_core.bootstrap import activate
        previous=sys.modules.get("torch");sys.modules["torch"]=types.ModuleType("torch")
        try:
            with self.assertRaisesRegex(RuntimeError,"before importing"):activate()
        finally:
            if previous is None:sys.modules.pop("torch",None)
            else:sys.modules["torch"]=previous
    def test_local_version_is_admitted(self):
        self.assertIs(self.adapter._guard_core(self.module("0.12.1+candidate")),False)
    def test_lazy_module_version_is_read(self):
        class Lazy(types.ModuleType):
            def __getattr__(self,name):
                if name=="__version__":return "0.12.1"
                raise AttributeError(name)
        self.assertIs(self.adapter._guard_core(Lazy("megatron.core")),False)
    def test_unknown_missing_and_post_versions_are_rejected(self):
        for value in (None,"invalid","0.12.2","0.12.1.post1","0.13.0"):
            with self.subTest(version=value),self.assertRaises(self.errors.UnsupportedAdapterVersion):self.adapter._guard_core(self.module(value))
    def test_required_guard_failure_propagates(self):
        self.adapter.register(self.patcher.register_module_patch);m=self.module("0.13.0");before=dict(vars(m))
        with self.assertRaises(self.errors.UnsupportedAdapterVersion):self.patcher._apply_module_patches(m)
        self.assertEqual(vars(m),before)
    def test_real_patch_ledger_rolls_back_required_failure(self):
        m=types.ModuleType("fixture.rollback");old=object();m.value=old
        @self.errors.required_patch
        def fail(module):
            self.patcher.patch_method(module,"value",object(),expected=old)
            raise self.errors.UnsupportedAdapterVersion("fixture")
        self.patcher.register_module_patch(m.__name__,fail)
        with self.assertRaises(self.errors.UnsupportedAdapterVersion):self.patcher._apply_module_patches(m)
        self.assertIs(m.value,old)
    def test_patch_method_refuses_stale_owner(self):
        m=types.SimpleNamespace(value=object())
        with self.assertRaises(self.patcher.MethodPatchConflict):self.patcher.patch_method(m,"value",object(),expected=object())
    def test_version_locks_agree(self):
        c=json.loads((ROOT/"compatibility.json").read_text());a=self.adapter;text=(ROOT/"pyproject.toml").read_text()
        self.assertEqual(c["framework_source"]["commit"],a.FRAMEWORK_COMMIT)
        self.assertEqual(c["upstream"]["source_commit"],a.UPSTREAM_COMMIT)
        self.assertEqual(tuple(c["upstream"]["admitted_versions"]),a.SUPPORTED_VERSIONS)
        self.assertIn("megatron-core=="+a.SUPPORTED_VERSIONS[0],text)
        self.assertEqual(text.count(a.FRAMEWORK_COMMIT),2)
        self.assertEqual(c["framework_source"]["version"],a.FRAMEWORK_VERSION)

if __name__=="__main__":unittest.main()
