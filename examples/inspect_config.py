"""Run in a separately prepared, version-pinned Jittor candidate environment."""
from jittor_megatron_core.bootstrap import activate
activate()
from megatron.core.transformer.transformer_config import TransformerConfig

print(TransformerConfig(num_layers=2, hidden_size=16, num_attention_heads=2,
                        use_cpu_initialization=True, normalization="LayerNorm"))
