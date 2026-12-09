# Validation records

Pinned-framework acceptance remains unverified; hashed candidate runs are retained below. Unit-suite internals remain0/109 per backend.

<a id="task-U-ALL"></a>
## U-ALL · Official unit-test suite

### Selection

```json
{
  "id": "U-ALL",
  "kind": "upstream_unit_suite",
  "sources": [
    {
      "path": "tests/unit_tests/data/test_bin_reader.py",
      "sha256": "b4bb295959754455ff98460c61cbb21a2c351eb884109065d1304cac2f6a59ac"
    },
    {
      "path": "tests/unit_tests/data/test_builder.py",
      "sha256": "58e2bb9b9183b11cb648448f316aa10d6efcb45b45b2a06806bd491214a2aca0"
    },
    {
      "path": "tests/unit_tests/data/test_gpt_dataset.py",
      "sha256": "c3b0655d6d5c814ff57f3f0f60e15fcd0e509b62edda3b3516606399590fa223"
    },
    {
      "path": "tests/unit_tests/data/test_multimodal_dataset.py",
      "sha256": "4d49b5d20e83d61ada3246af86af0d408a34c3334fb85812763b717ac4096a58"
    },
    {
      "path": "tests/unit_tests/data/test_preprocess_data.py",
      "sha256": "b1f403b06e7c72eeda5090001eab09c88e8cba143605b8cf4977052a91791f67"
    },
    {
      "path": "tests/unit_tests/data/test_preprocess_mmdata.py",
      "sha256": "cfd4055ada28f84ce53d2f706172b656159d58dac3c4d89e605bc1d231e79c8a"
    },
    {
      "path": "tests/unit_tests/dist_checkpointing/models/test_bert_model.py",
      "sha256": "5fcb9dc1afd2c9ff2afaca8e1fb9d423035baef3c1f7e5eac5a45b331dcb1f25"
    },
    {
      "path": "tests/unit_tests/dist_checkpointing/models/test_gpt_model.py",
      "sha256": "c231f525cec23ba0e2063faa11e3aa9e08bd26fe36241b0f6a2996b05049ed2a"
    },
    {
      "path": "tests/unit_tests/dist_checkpointing/models/test_mamba.py",
      "sha256": "c3d92cd4b2624ce8bd466e2bcafcb335bdf11493c46c8bcdf45eba99988e6316"
    },
    {
      "path": "tests/unit_tests/dist_checkpointing/models/test_mlp_glu.py",
      "sha256": "7cc46cffa2b5508df0caac978583ade7f77011144f651deec3c12161c9414266"
    },
    {
      "path": "tests/unit_tests/dist_checkpointing/models/test_moe_experts.py",
      "sha256": "3cdfeefea1518ac67ae321b89b7929e915ac31eca67c2e207b3e3dd2083c9e4f"
    },
    {
      "path": "tests/unit_tests/dist_checkpointing/models/test_t5_model.py",
      "sha256": "20eb071c49d28da3104bd9cde198e804351392d756178826fd24587576ca04a5"
    },
    {
      "path": "tests/unit_tests/dist_checkpointing/test_async_save.py",
      "sha256": "22bad49dd6478164335664c2cb8c3da50277538cf5efa67ccd0ebcf08c1911dd"
    },
    {
      "path": "tests/unit_tests/dist_checkpointing/test_flattened_resharding.py",
      "sha256": "0035ac328d3713aed21787796aa9d17ac762731b9b5917c3c897ac6b2bfacb84"
    },
    {
      "path": "tests/unit_tests/dist_checkpointing/test_fp8.py",
      "sha256": "1b797ea1a2dcc57f8a0543997e6e20c8a990336986dbe4a11e4153d3c5856394"
    },
    {
      "path": "tests/unit_tests/dist_checkpointing/test_fully_parallel.py",
      "sha256": "facae0524c7c412bf99d236cdff775e67f1d46d8547f9beec5d7bfd42d1d543a"
    },
    {
      "path": "tests/unit_tests/dist_checkpointing/test_global_metadata_reuse.py",
      "sha256": "99f88a0f807662b811e1071810a5a8bfaf9825c3775b866c0cae460dd63bd735"
    },
    {
      "path": "tests/unit_tests/dist_checkpointing/test_local.py",
      "sha256": "9fcb116220e9394545ee38e2d78740a69791edb35098448435197d28bcb6ec86"
    },
    {
      "path": "tests/unit_tests/dist_checkpointing/test_mapping.py",
      "sha256": "53c2fb2b51670a4f6d8b882408649115bc88a6518fef6548294d5483d87b4f2f"
    },
    {
      "path": "tests/unit_tests/dist_checkpointing/test_nonpersistent.py",
      "sha256": "3621367b8d013fb73f7e1b7e18a83eab2ea157f8d12f0896dbcb113efb0742c2"
    },
    {
      "path": "tests/unit_tests/dist_checkpointing/test_optimizer.py",
      "sha256": "6e55c80821b7f27768f96653996ca0b40cd70e7d392ad7a50d62c8c3bc83c022"
    },
    {
      "path": "tests/unit_tests/dist_checkpointing/test_replication.py",
      "sha256": "0e38b590cada48408ce2df522df57e5180bb14c0c61bf2860042426effedd8ca"
    },
    {
      "path": "tests/unit_tests/dist_checkpointing/test_serialization.py",
      "sha256": "725ee221d209d18de6ee165c466780592f81a8bc83992a38dc9fdb8b46788d53"
    },
    {
      "path": "tests/unit_tests/dist_checkpointing/test_torch_dist.py",
      "sha256": "11951413a609c973884ed7b03b89aaa8dfa5438b2aa89b81605e600d421039f5"
    },
    {
      "path": "tests/unit_tests/distributed/test_finalize_model_grads.py",
      "sha256": "7d026da1d9ea809661db201df88d7cddf47aa647b63184c0aa58e15914cee07c"
    },
    {
      "path": "tests/unit_tests/distributed/test_grad_reduce_for_replicated_embedder.py",
      "sha256": "ef95f0b6d2ee988b83b3a257ae196d1fc9102fb8736373f4867b936e47232588"
    },
    {
      "path": "tests/unit_tests/distributed/test_grad_sync_with_expert_parallel.py",
      "sha256": "60f11a77efaeaa7650dee92ff9c3abcf35bd0c3635360baff225ae1fdcb479fc"
    },
    {
      "path": "tests/unit_tests/distributed/test_param_and_grad_buffer.py",
      "sha256": "8a88157f2e0633f9816246ad0eac6fae32fe5f493bed9409106105f0a9448deb"
    },
    {
      "path": "tests/unit_tests/distributed/test_torch_fully_sharded_parallel.py",
      "sha256": "9a078cd677e67b6c77ad82ac2cc792bd05eaa57604e5f36f0a51f0b9a7e6929c"
    },
    {
      "path": "tests/unit_tests/export/trtllm/test_distributed_fp8.py",
      "sha256": "342a90ddceffffcfb0ba8104e30f468a8f1686fe8edf1db995ee04f2ab1f51fa"
    },
    {
      "path": "tests/unit_tests/export/trtllm/test_single_device_fp8.py",
      "sha256": "2b6f2e375e7200acc8c46a68b4a62ff6b9235b932dd976d3b0e49821c74a6516"
    },
    {
      "path": "tests/unit_tests/export/trtllm/test_trtllm_distributed_gpu_converter.py",
      "sha256": "13e7b530502a3b66b15d142e497013807357b3f66b745c653665e440568833b8"
    },
    {
      "path": "tests/unit_tests/export/trtllm/test_trtllm_helper.py",
      "sha256": "4b92e6c07a4b795f4f19c193e962cd2f6ba91663d396e70b3b8c00d736700f7b"
    },
    {
      "path": "tests/unit_tests/export/trtllm/test_trtllm_layers.py",
      "sha256": "7b98dacb6dbda465d8e70f2ed734ba22050d9c15275cdf79fc2544ca2290c8c0"
    },
    {
      "path": "tests/unit_tests/export/trtllm/test_trtllm_single_device_converter.py",
      "sha256": "8e010d0b9320b0801fdf13fc570fade2ac31f19f1f5cf393be1ce6f67de9bb6f"
    },
    {
      "path": "tests/unit_tests/fusions/test_swiglu_fusion.py",
      "sha256": "20cd01bfffa16a88b8a86fe954bc657629c4a3304b532b9450f9fcfe1962ef4e"
    },
    {
      "path": "tests/unit_tests/fusions/test_torch_softmax.py",
      "sha256": "4c483d730e2778decd557f164a88c3cb186cdb54e686c2ded0afd6173ebecc2b"
    },
    {
      "path": "tests/unit_tests/inference/engines/test_dynamic_engine.py",
      "sha256": "7b9de380e0571cd6170bf7cb34c73b39b6d0bcb7e9d4b9edd4790654269ce9fc"
    },
    {
      "path": "tests/unit_tests/inference/engines/test_static_engine.py",
      "sha256": "7f55b83ebf7fb52dffd9a24f5f754969aba45149de78a1b8590eecec1e65ca28"
    },
    {
      "path": "tests/unit_tests/inference/model_inference_wrappers/gpt/test_gpt_inference_wrapper.py",
      "sha256": "83161bf54fc611bad1e794deb34de0f73d4765f2cb561bdd6a48561533e60987"
    },
    {
      "path": "tests/unit_tests/inference/model_inference_wrappers/t5/test_t5_inference_wrapper.py",
      "sha256": "42ec861d1e3331fe3d413d4f5da692d2d85330a661a68596abe19af9d319c7ee"
    },
    {
      "path": "tests/unit_tests/inference/model_inference_wrappers/test_model_inference_wrapper_config.py",
      "sha256": "c577df6318433386e61256bcbb62b2567128a4ee0f1c40890288f530ff6a8e4c"
    },
    {
      "path": "tests/unit_tests/inference/test_common_inference_params.py",
      "sha256": "c8b729efeb39496e089113299f1f32626301d549ce1f0614c56c31f20d2e1297"
    },
    {
      "path": "tests/unit_tests/inference/test_flash_decode.py",
      "sha256": "1780a237a1a07a20c90212e7657d7081ec3485bdad23b6daee80cac1431d5b06"
    },
    {
      "path": "tests/unit_tests/inference/test_inference_utils.py",
      "sha256": "2af6a256cd69adc9126c73a5496dab53caed9569d83c7e87698f7abf83439612"
    },
    {
      "path": "tests/unit_tests/inference/test_scheduler.py",
      "sha256": "eeec4223356a1ef4a6b6a3f7fedbfaf848f2c4590c131948a1f73dd689e2198a"
    },
    {
      "path": "tests/unit_tests/inference/text_generation_controllers/test_encoder_decoder_text_generation_controller.py",
      "sha256": "9deaf0b02687266e98bbd8ec0b7990a9d581af76723f364f12210c413a81fe22"
    },
    {
      "path": "tests/unit_tests/inference/text_generation_controllers/test_simple_text_generation_controller.py",
      "sha256": "ca05db8c20b3199a1e521a4e87b9e11cd9e378aa7aca7245e03693f2a296273e"
    },
    {
      "path": "tests/unit_tests/inference/text_generation_controllers/test_vlm_text_generation_controller.py",
      "sha256": "7e378d6df14c6292f6d6ae3e5eaa2d09174862ce763f969c1e2dd6712f51e9f6"
    },
    {
      "path": "tests/unit_tests/models/test_base_embedding.py",
      "sha256": "d849e4258caafdf83a33c325f2c0fdf7d78cb8b1e36663685ab6e8dc4f96845e"
    },
    {
      "path": "tests/unit_tests/models/test_bert_model.py",
      "sha256": "0f62e26b617899521f176b04d4dbce97f13e19cf24c97aac85622cd270c59a41"
    },
    {
      "path": "tests/unit_tests/models/test_clip_vit_model.py",
      "sha256": "f17e02289933c4e3fe5026b67c128edb00a9ac4dee1a386c7ce89f6f8d91f16b"
    },
    {
      "path": "tests/unit_tests/models/test_gpt_model.py",
      "sha256": "e0e1007fcfbd5313bea04df484fe55a9130af37504e76ee2260f697e7dd4109c"
    },
    {
      "path": "tests/unit_tests/models/test_heterogeneous_gpt_model.py",
      "sha256": "7cccc45b0252912c3588258e8d6b9fd99fb1686c0cd62c5c53e06d24456ecfae"
    },
    {
      "path": "tests/unit_tests/models/test_llava_model.py",
      "sha256": "5ae053d35f60b59637f6e6ccddbeb35ae0d79804e7b6a83b7a72f478a7d34ce1"
    },
    {
      "path": "tests/unit_tests/models/test_mamba_model.py",
      "sha256": "c9a26cfab8e8cc04b6ac37da6265c9756f545fadb5279fb9383c45512b31c59f"
    },
    {
      "path": "tests/unit_tests/models/test_multimodal_projector.py",
      "sha256": "ad39636dce3122b39e0cf2a3eafcdbb6dea8783efb0fd972fd2407c9d4fa0de0"
    },
    {
      "path": "tests/unit_tests/models/test_radio_model.py",
      "sha256": "e4918bfbb6a46f60dd763c846f18a6c20597a72650cf197f482e049d33e9897d"
    },
    {
      "path": "tests/unit_tests/models/test_t5_model.py",
      "sha256": "6599bc8e671abdd99629b22d7ffcc4e73fb805446f25e64807fdecbec864ca75"
    },
    {
      "path": "tests/unit_tests/pipeline_parallel/test_helpers.py",
      "sha256": "a1d2d155452cd66247c4008b5646765ad05b202e250b3d0165f99d03140def09"
    },
    {
      "path": "tests/unit_tests/pipeline_parallel/test_schedules.py",
      "sha256": "055870efa2cfec6cddbc6337eabd80bf688fb723e73d5a58c794ec6057678a82"
    },
    {
      "path": "tests/unit_tests/post_training/test_modelopt_module_spec.py",
      "sha256": "1bbe1f5e4100929f9e72387d22a048f4a652f71f40fe8483c38d31dd06700d07"
    },
    {
      "path": "tests/unit_tests/ssm/test_mamba_block.py",
      "sha256": "a570b26a64a9c02a676a234dd5ae451d4033c930ab97295fb8969c861171dfc9"
    },
    {
      "path": "tests/unit_tests/ssm/test_mamba_hybrid_layer_allocation.py",
      "sha256": "3e9c7843c054667021ad7d27f00b05dff736868f6d531b2496ba5093893852c9"
    },
    {
      "path": "tests/unit_tests/ssm/test_mamba_layer.py",
      "sha256": "33f77b901ba6476c29bb7856793aa56f64f597967d7f1f903a2cafb1a686d36c"
    },
    {
      "path": "tests/unit_tests/ssm/test_mamba_mixer.py",
      "sha256": "eb3bd9723eccb677a403400c606b4bff21589a2f2707b7e549a6a1ade3ecf40a"
    },
    {
      "path": "tests/unit_tests/tensor_parallel/test_cross_entropy.py",
      "sha256": "fc47228c96b634527c44271761f43bce273a2707ad2182989515636f5c10c68b"
    },
    {
      "path": "tests/unit_tests/tensor_parallel/test_data.py",
      "sha256": "727864d79e94312cd54263920fa5d14b307db834134e883c1c2c7f753bf4675f"
    },
    {
      "path": "tests/unit_tests/tensor_parallel/test_initialization.py",
      "sha256": "1f66dd9651705180c24ffcaef3eb7fa95b3ecce03251abdb8db2753270445065"
    },
    {
      "path": "tests/unit_tests/tensor_parallel/test_layers.py",
      "sha256": "b383df153b0bc803162a8c75f07ccc5407d065f03b6775c95303a575a712ccad"
    },
    {
      "path": "tests/unit_tests/tensor_parallel/test_mappings.py",
      "sha256": "7dde4c89b37ba8e455b71dd61612d11ad914d52a8db953ed2a2a1f98ae686d09"
    },
    {
      "path": "tests/unit_tests/tensor_parallel/test_random.py",
      "sha256": "a2ce937ca24482837c9033b164ac9f46fa3d564def0b4444609f1947d3a2e6ed"
    },
    {
      "path": "tests/unit_tests/tensor_parallel/test_tensor_parallel_utils.py",
      "sha256": "8bab0159004c1c5150eed97fccf6fa6b2e3a0ba326f6b36dfd90e2e3cda782b9"
    },
    {
      "path": "tests/unit_tests/test_basic.py",
      "sha256": "9dc8d0236a6606ea894521188b58f7e91554aaadfd2e5625d00b7dfeb002678c"
    },
    {
      "path": "tests/unit_tests/test_checkpointing.py",
      "sha256": "e8c8a385d3be306d9cc14164579f9042e491ede9398c2807ee8fe0e41dd756c4"
    },
    {
      "path": "tests/unit_tests/test_imports.py",
      "sha256": "88663e06b7ca76fffa79c10e9eb438db43e2a3d7d56f7b23d1b0ab9954a71ff6"
    },
    {
      "path": "tests/unit_tests/test_inference.py",
      "sha256": "0498825f168b903851d7553807600ed876f72712d44f5f79e04095b838ebae52"
    },
    {
      "path": "tests/unit_tests/test_local_multi_tensor_fns.py",
      "sha256": "81579b651a781d398dadcf8fbf441d743aaa124a87fe5a20f9c177d3b1ce9b18"
    },
    {
      "path": "tests/unit_tests/test_model_configs.py",
      "sha256": "6c2574356b81237f8f8c40203129ad6be42ae3070786976c32e5a3c50e5b460e"
    },
    {
      "path": "tests/unit_tests/test_num_microbatches_calculator.py",
      "sha256": "febdea1b4887f6cc2dc1df95632f215d039518a6e762bdf81ebae859930025e5"
    },
    {
      "path": "tests/unit_tests/test_optimizer.py",
      "sha256": "fcce95a0d3cf83570cd9375a7a1b9019ef79426b174c742a04577316e52bcbb8"
    },
    {
      "path": "tests/unit_tests/test_optimizer_cpu_offloading.py",
      "sha256": "5c66fabc0a7c64b4702ba599f6e83f9ef2df6277659622e900f06224f3f2c1c9"
    },
    {
      "path": "tests/unit_tests/test_optimizer_param_scheduler.py",
      "sha256": "04ebae40cde0b4407e1ddac4dcc5447ddb605ee4f78ec695aaa43e4bd8b09364"
    },
    {
      "path": "tests/unit_tests/test_parallel_state.py",
      "sha256": "a969041976f7320763a9701e7d99e0fcbb221192837fc5ed2f21e7b4f7413392"
    },
    {
      "path": "tests/unit_tests/test_process_groups_config.py",
      "sha256": "323d09912118bebd25a7e689e85cd213d95e31c159b1c987ae0b5ec6fb1dec3e"
    },
    {
      "path": "tests/unit_tests/test_tokenizer.py",
      "sha256": "40221e1a195e71b1b80fa77ef0cb8c9b0b6eb30cdf1d1e891b475869c26895d2"
    },
    {
      "path": "tests/unit_tests/test_training.py",
      "sha256": "4dcdaabc36fb223310cb9d86363679bbd59552357ba4649a1eb3969682617f58"
    },
    {
      "path": "tests/unit_tests/test_utils.py",
      "sha256": "e44d880fba57d14f4ffe24e053059ee000545742435838af814a6bcea5e756c5"
    },
    {
      "path": "tests/unit_tests/transformer/moe/test_a2a_token_dispatcher.py",
      "sha256": "a079fa8831aea5160aec3693c719da00488072e7c9a4cb91a02c6137f06ea8d3"
    },
    {
      "path": "tests/unit_tests/transformer/moe/test_aux_loss.py",
      "sha256": "cd5b76d473f701a3fa11aa666818acdae1637c22fe1b7e72bf363be5aa81c8f3"
    },
    {
      "path": "tests/unit_tests/transformer/moe/test_grouped_mlp.py",
      "sha256": "c18fd87e6a2a6bf5d454db64b4d26ab46ea0b40d6ce43bf5b9ca4e646d73803e"
    },
    {
      "path": "tests/unit_tests/transformer/moe/test_moe_layer.py",
      "sha256": "bb788ccbaa1137e67ded15f5086352b96bba2edb2961c8ad5a2d5ea5ae598ba7"
    },
    {
      "path": "tests/unit_tests/transformer/moe/test_moe_layer_discrepancy.py",
      "sha256": "63ee2aa1ff294a787aa9a6dc9ebdf23fdb4527c569bcdeaff34b4066b56735b2"
    },
    {
      "path": "tests/unit_tests/transformer/moe/test_routers.py",
      "sha256": "cfb71ea6c7a8b31454be0716f7050ff29fb859848f71e36e210fda6da6d59262"
    },
    {
      "path": "tests/unit_tests/transformer/moe/test_sequential_mlp.py",
      "sha256": "91d0ae43cd8249ea216f3ce4caaa48fa275534e5f12c5b6e6837b87249d3d899"
    },
    {
      "path": "tests/unit_tests/transformer/moe/test_shared_experts.py",
      "sha256": "f96f84507ec585387e5ffeed05a1d9d31064e5524c5909c3103968e44943a9d0"
    },
    {
      "path": "tests/unit_tests/transformer/moe/test_token_dispatcher.py",
      "sha256": "f9e1f9635519ba19900001db45d532a7fc739cf6b3f086191493b1394046d555"
    },
    {
      "path": "tests/unit_tests/transformer/moe/test_upcycling.py",
      "sha256": "10d0a2ffbd23d3eaf70ce4e4f9e2a22b6ee9f90ed78585ee684963188ca9805b"
    },
    {
      "path": "tests/unit_tests/transformer/test_attention.py",
      "sha256": "e3a19231817f55459fbf9e4f3a6a57658459c2730d1507f897350f84080d5b67"
    },
    {
      "path": "tests/unit_tests/transformer/test_mlp.py",
      "sha256": "58936d34124cd9523fc7a8cc1bee9c83e3b9951d1e47bfe85bbbbd58ab4bccc7"
    },
    {
      "path": "tests/unit_tests/transformer/test_module.py",
      "sha256": "74129b0f82432d302037b616e2c5cdf7be98f976dee56cbba882594ea3dc3c2e"
    },
    {
      "path": "tests/unit_tests/transformer/test_multi_latent_attention.py",
      "sha256": "5474887495ef468644efddbbefb34ef72f3213166b0dc5382953ede26e1c9251"
    },
    {
      "path": "tests/unit_tests/transformer/test_multi_token_prediction.py",
      "sha256": "b14075e917f1ee0d81568e477d0fcd20b81baee60abef2b2f0e689c8322056f2"
    },
    {
      "path": "tests/unit_tests/transformer/test_relative_attention.py",
      "sha256": "44e70b4527a556bf8fc9dba4ef5c5e07de09b595b884287a46cc0aab06307f4d"
    },
    {
      "path": "tests/unit_tests/transformer/test_retro_attention.py",
      "sha256": "63222460beb61ed511ba18de40857079df0244bfa7b240702f26f7740283fb05"
    },
    {
      "path": "tests/unit_tests/transformer/test_rope.py",
      "sha256": "1b1f069d470ce14d54ea5e4e5de8c18bf3440bc1db3dd8befdd723860225583c"
    },
    {
      "path": "tests/unit_tests/transformer/test_spec_customization.py",
      "sha256": "42e021e1dcdcccce6ac65e098585cf471ac90d8703953e3945cec836e220a420"
    },
    {
      "path": "tests/unit_tests/transformer/test_transformer_block.py",
      "sha256": "17b3f1ad4d53996be9b7c02122e5bd91a01d19bcf69306ea91ba9307ac78f5d2"
    },
    {
      "path": "tests/unit_tests/transformer/test_transformer_layer.py",
      "sha256": "4e268b89859e80785689b94d7227bffc2c91377ecafe5d472fd0a50226b571eb"
    }
  ],
  "protocol": {},
  "published_pin": {
    "cuda": "unverified",
    "rocm": "unverified",
    "ascend": "unverified"
  }
}
```

### Pinned-version results

| Device | Result |
| --- | --- |
| CUDA | Unverified |
| ROCm | Unverified |
| Ascend | Unverified |

<a id="task-T001"></a>
## T001 · BERT pretraining

### Selection

```json
{
  "id": "T001",
  "kind": "official_training_entry",
  "sources": [
    {
      "path": "pretrain_bert.py",
      "sha256": "e4959f63aa90e84324a297377546101a55fb7f0040c6fe9a7c1f646706d7496c"
    }
  ],
  "protocol": {
    "training_steps": 50,
    "evaluation": "至少一次原脚本评估",
    "checkpoint": "真实落盘，新训练进程加载模型/优化器/RNG/迭代状态",
    "continuation_steps": 5,
    "reference": "同配置原生 PyTorch，核对损失、更新及续训结果",
    "input_policy": "官方格式的数据/分词器；生成样本须标明来源和哈希，不替换脚本内部数据/前向函数",
    "architecture_policy": "执行前冻结官方样例结构、dtype、并行与数据；仅数据路径、验证迭代数、单机启动参数可按协议声明覆盖，不能验证后缩模型改口径"
  },
  "published_pin": {
    "cuda": "unverified",
    "rocm": "unverified",
    "ascend": "unverified"
  }
}
```

### Pinned-version results

| Device | Result |
| --- | --- |
| CUDA | Unverified |
| ROCm | Unverified |
| Ascend | Unverified |

<a id="task-T002"></a>
## T002 · GPT pretraining

### Selection

```json
{
  "id": "T002",
  "kind": "official_training_entry",
  "sources": [
    {
      "path": "pretrain_gpt.py",
      "sha256": "7afcf96aba37957c8295f078e6f72756ce5e15beb4cdb721e25613574d545eb9"
    }
  ],
  "protocol": {
    "training_steps": 50,
    "evaluation": "至少一次原脚本评估",
    "checkpoint": "真实落盘，新训练进程加载模型/优化器/RNG/迭代状态",
    "continuation_steps": 5,
    "reference": "同配置原生 PyTorch，核对损失、更新及续训结果",
    "input_policy": "官方格式的数据/分词器；生成样本须标明来源和哈希，不替换脚本内部数据/前向函数",
    "architecture_policy": "执行前冻结官方样例结构、dtype、并行与数据；仅数据路径、验证迭代数、单机启动参数可按协议声明覆盖，不能验证后缩模型改口径"
  },
  "published_pin": {
    "cuda": "unverified",
    "rocm": "unverified",
    "ascend": "unverified"
  }
}
```

### Pinned-version results

| Device | Result |
| --- | --- |
| CUDA | Unverified |
| ROCm | Unverified |
| Ascend | Unverified |

<a id="task-T003"></a>
## T003 · ICT retrieval pretraining

### Selection

```json
{
  "id": "T003",
  "kind": "official_training_entry",
  "sources": [
    {
      "path": "pretrain_ict.py",
      "sha256": "d1e5b1f0b6a3c5c3826643d8719b93a74982c50b6f19f24a78804a950178757c"
    }
  ],
  "protocol": {
    "training_steps": 50,
    "evaluation": "至少一次原脚本评估",
    "checkpoint": "真实落盘，新训练进程加载模型/优化器/RNG/迭代状态",
    "continuation_steps": 5,
    "reference": "同配置原生 PyTorch，核对损失、更新及续训结果",
    "input_policy": "官方格式的数据/分词器；生成样本须标明来源和哈希，不替换脚本内部数据/前向函数",
    "architecture_policy": "执行前冻结官方样例结构、dtype、并行与数据；仅数据路径、验证迭代数、单机启动参数可按协议声明覆盖，不能验证后缩模型改口径"
  },
  "published_pin": {
    "cuda": "unverified",
    "rocm": "unverified",
    "ascend": "unverified"
  }
}
```

### Pinned-version results

| Device | Result |
| --- | --- |
| CUDA | Unverified |
| ROCm | Unverified |
| Ascend | Unverified |

<a id="task-T004"></a>
## T004 · Mamba pretraining

### Selection

```json
{
  "id": "T004",
  "kind": "official_training_entry",
  "sources": [
    {
      "path": "pretrain_mamba.py",
      "sha256": "baf230b3e5997510aadbe3b67510946848681c97ebdfd4899a9beef0d2eec380"
    }
  ],
  "protocol": {
    "training_steps": 50,
    "evaluation": "至少一次原脚本评估",
    "checkpoint": "真实落盘，新训练进程加载模型/优化器/RNG/迭代状态",
    "continuation_steps": 5,
    "reference": "同配置原生 PyTorch，核对损失、更新及续训结果",
    "input_policy": "官方格式的数据/分词器；生成样本须标明来源和哈希，不替换脚本内部数据/前向函数",
    "architecture_policy": "执行前冻结官方样例结构、dtype、并行与数据；仅数据路径、验证迭代数、单机启动参数可按协议声明覆盖，不能验证后缩模型改口径"
  },
  "published_pin": {
    "cuda": "unverified",
    "rocm": "unverified",
    "ascend": "unverified"
  }
}
```

### Pinned-version results

| Device | Result |
| --- | --- |
| CUDA | Unverified |
| ROCm | Unverified |
| Ascend | Unverified |

<a id="task-T005"></a>
## T005 · RETRO pretraining

### Selection

```json
{
  "id": "T005",
  "kind": "official_training_entry",
  "sources": [
    {
      "path": "pretrain_retro.py",
      "sha256": "52b3408f0dbe30f8f92def0fdf66b60dda48281c9370b2980ee7b4c8a8c49880"
    }
  ],
  "protocol": {
    "training_steps": 50,
    "evaluation": "至少一次原脚本评估",
    "checkpoint": "真实落盘，新训练进程加载模型/优化器/RNG/迭代状态",
    "continuation_steps": 5,
    "reference": "同配置原生 PyTorch，核对损失、更新及续训结果",
    "input_policy": "官方格式的数据/分词器；生成样本须标明来源和哈希，不替换脚本内部数据/前向函数",
    "architecture_policy": "执行前冻结官方样例结构、dtype、并行与数据；仅数据路径、验证迭代数、单机启动参数可按协议声明覆盖，不能验证后缩模型改口径"
  },
  "published_pin": {
    "cuda": "unverified",
    "rocm": "unverified",
    "ascend": "unverified"
  }
}
```

### Pinned-version results

| Device | Result |
| --- | --- |
| CUDA | Unverified |
| ROCm | Unverified |
| Ascend | Unverified |

<a id="task-T006"></a>
## T006 · T5 pretraining

### Selection

```json
{
  "id": "T006",
  "kind": "official_training_entry",
  "sources": [
    {
      "path": "pretrain_t5.py",
      "sha256": "9bea1daf4c09353ad628b57a6b8e71b2b70f2cc2e84de2df852c22c21ccc5ac6"
    }
  ],
  "protocol": {
    "training_steps": 50,
    "evaluation": "至少一次原脚本评估",
    "checkpoint": "真实落盘，新训练进程加载模型/优化器/RNG/迭代状态",
    "continuation_steps": 5,
    "reference": "同配置原生 PyTorch，核对损失、更新及续训结果",
    "input_policy": "官方格式的数据/分词器；生成样本须标明来源和哈希，不替换脚本内部数据/前向函数",
    "architecture_policy": "执行前冻结官方样例结构、dtype、并行与数据；仅数据路径、验证迭代数、单机启动参数可按协议声明覆盖，不能验证后缩模型改口径"
  },
  "published_pin": {
    "cuda": "unverified",
    "rocm": "unverified",
    "ascend": "unverified"
  }
}
```

### Pinned-version results

| Device | Result |
| --- | --- |
| CUDA | Unverified |
| ROCm | Unverified |
| Ascend | Unverified |

<a id="task-T007"></a>
## T007 · Vision classification pretraining

### Selection

```json
{
  "id": "T007",
  "kind": "official_training_entry",
  "sources": [
    {
      "path": "pretrain_vision_classify.py",
      "sha256": "8c415f06b69097e628a809934d3caac90d4b7552237e7d7c86b4e2d6f41b09b6"
    }
  ],
  "protocol": {
    "training_steps": 50,
    "evaluation": "至少一次原脚本评估",
    "checkpoint": "真实落盘，新训练进程加载模型/优化器/RNG/迭代状态",
    "continuation_steps": 5,
    "reference": "同配置原生 PyTorch，核对损失、更新及续训结果",
    "input_policy": "官方格式的数据/分词器；生成样本须标明来源和哈希，不替换脚本内部数据/前向函数",
    "architecture_policy": "执行前冻结官方样例结构、dtype、并行与数据；仅数据路径、验证迭代数、单机启动参数可按协议声明覆盖，不能验证后缩模型改口径"
  },
  "published_pin": {
    "cuda": "unverified",
    "rocm": "unverified",
    "ascend": "unverified"
  }
}
```

### Pinned-version results

| Device | Result |
| --- | --- |
| CUDA | Unverified |
| ROCm | Unverified |
| Ascend | Unverified |

<a id="task-T008"></a>
## T008 · DINO pretraining

### Selection

```json
{
  "id": "T008",
  "kind": "official_training_entry",
  "sources": [
    {
      "path": "pretrain_vision_dino.py",
      "sha256": "ad65994019569a49029a52735068ca42050f0fd9e560d9c60658296a2473c458"
    }
  ],
  "protocol": {
    "training_steps": 50,
    "evaluation": "至少一次原脚本评估",
    "checkpoint": "真实落盘，新训练进程加载模型/优化器/RNG/迭代状态",
    "continuation_steps": 5,
    "reference": "同配置原生 PyTorch，核对损失、更新及续训结果",
    "input_policy": "官方格式的数据/分词器；生成样本须标明来源和哈希，不替换脚本内部数据/前向函数",
    "architecture_policy": "执行前冻结官方样例结构、dtype、并行与数据；仅数据路径、验证迭代数、单机启动参数可按协议声明覆盖，不能验证后缩模型改口径"
  },
  "published_pin": {
    "cuda": "unverified",
    "rocm": "unverified",
    "ascend": "unverified"
  }
}
```

### Pinned-version results

| Device | Result |
| --- | --- |
| CUDA | Unverified |
| ROCm | Unverified |
| Ascend | Unverified |

<a id="task-T009"></a>
## T009 · Vision inpainting pretraining

### Selection

```json
{
  "id": "T009",
  "kind": "official_training_entry",
  "sources": [
    {
      "path": "pretrain_vision_inpaint.py",
      "sha256": "d39602527ca7184cbb748b5b1295de6fb84c405e1188d86eba3c152a283e1b9e"
    }
  ],
  "protocol": {
    "training_steps": 50,
    "evaluation": "至少一次原脚本评估",
    "checkpoint": "真实落盘，新训练进程加载模型/优化器/RNG/迭代状态",
    "continuation_steps": 5,
    "reference": "同配置原生 PyTorch，核对损失、更新及续训结果",
    "input_policy": "官方格式的数据/分词器；生成样本须标明来源和哈希，不替换脚本内部数据/前向函数",
    "architecture_policy": "执行前冻结官方样例结构、dtype、并行与数据；仅数据路径、验证迭代数、单机启动参数可按协议声明覆盖，不能验证后缩模型改口径"
  },
  "published_pin": {
    "cuda": "unverified",
    "rocm": "unverified",
    "ascend": "unverified"
  }
}
```

### Pinned-version results

| Device | Result |
| --- | --- |
| CUDA | Unverified |
| ROCm | Unverified |
| Ascend | Unverified |

<a id="task-T010"></a>
## T010 · Vision-language pretraining

### Selection

```json
{
  "id": "T010",
  "kind": "official_training_entry",
  "sources": [
    {
      "path": "pretrain_vlm.py",
      "sha256": "f791aa9a6f0f03aecd4835adf4295684b829b77a582f6179f3f62fc9e7f3ee48"
    }
  ],
  "protocol": {
    "training_steps": 50,
    "evaluation": "至少一次原脚本评估",
    "checkpoint": "真实落盘，新训练进程加载模型/优化器/RNG/迭代状态",
    "continuation_steps": 5,
    "reference": "同配置原生 PyTorch，核对损失、更新及续训结果",
    "input_policy": "官方格式的数据/分词器；生成样本须标明来源和哈希，不替换脚本内部数据/前向函数",
    "architecture_policy": "执行前冻结官方样例结构、dtype、并行与数据；仅数据路径、验证迭代数、单机启动参数可按协议声明覆盖，不能验证后缩模型改口径"
  },
  "published_pin": {
    "cuda": "unverified",
    "rocm": "unverified",
    "ascend": "unverified"
  }
}
```

### Pinned-version results

| Device | Result |
| --- | --- |
| CUDA | Unverified |
| ROCm | Unverified |
| Ascend | Unverified |

<a id="task-M001"></a>
## M001 · MLP exact GELU, FP32

### Selection

```json
{
  "id": "M001",
  "kind": "core_model_contract",
  "sources": [
    {
      "path": "megatron/core/transformer/mlp.py",
      "sha256": "c9f6732c14ac46aaa86ef7b1b4331cbd79186785574e8e5429f720a2ba69e178"
    },
    {
      "path": "megatron/core/transformer/spec_utils.py",
      "sha256": "72adaee5d3606672481fc58ed35f6a1677db4923694753bc67d6cc0398426391"
    }
  ],
  "protocol": {
    "training_steps": 3,
    "recovered_step": "新建模型/优化器加载后复算第三步，不冒称新进程重启",
    "required_comparisons": [
      "输出",
      "loss",
      "每个参数梯度",
      "每个参数更新",
      "保存后的恢复续训"
    ],
    "parameter_tensors_per_rank": 4,
    "expected_trace_fields": 44,
    "optimizer_state_note": "通过恢复后的更新验证状态，未单独记录的内部字段不能冒称已逐元素比对"
  },
  "published_pin": {
    "cuda": "unverified",
    "rocm": "unverified",
    "ascend": "unverified"
  }
}
```

### Pinned-version results

| Device | Result |
| --- | --- |
| CUDA | Unverified |
| ROCm | Unverified |
| Ascend | Unverified |

### Candidate execution records

Measured with unmerged framework changes, before package initialization. Each record retains its actual reference backend.

| Device | Fields | Max abs error | Fallback | Source | Evidence |
| --- | ---: | ---: | ---: | --- | --- |
| cuda | 44 | 1.4901161193847656e-08 |0| [manifest](../support/candidates/455e12b72b08c456b2cb6c88740b8ce69bf6e8336b4612aa7bfe5ee7b63b7d2e.json) | [review](../support/evidence/cuda-M001-0.json) |
| ascend | 44 | 1.1920928955078125e-07 |0| [manifest](../support/candidates/455e12b72b08c456b2cb6c88740b8ce69bf6e8336b4612aa7bfe5ee7b63b7d2e.json) | [review](../support/evidence/ascend-M001-0.json) |

```json
[
  {
    "task_id": "M001",
    "backend": "cuda",
    "status": "fully_verified_candidate",
    "evidence": [
      {
        "path": "support/evidence/cuda-M001-0.json",
        "raw_sha256": "af9783ed20437b1307fc8496787486f2c044e342c83378412acc56a47ff4680a"
      }
    ],
    "jittor_job": 251894,
    "framework_base": "b5e88da1d1f664c714e2feb7924cae15ad402ddb",
    "source_scope": "baseline32",
    "reference_backend": "native CUDA",
    "trace_fields": 44,
    "max_abs": 1.4901161193847656e-08,
    "fallback_count": 0,
    "publication_state": "uncommitted_candidate_not_public_pin",
    "source_manifest": {
      "path": "support/candidates/455e12b72b08c456b2cb6c88740b8ce69bf6e8336b4612aa7bfe5ee7b63b7d2e.json",
      "raw_sha256": "455e12b72b08c456b2cb6c88740b8ce69bf6e8336b4612aa7bfe5ee7b63b7d2e"
    }
  },
  {
    "task_id": "M001",
    "backend": "ascend",
    "status": "fully_verified_candidate",
    "evidence": [
      {
        "path": "support/evidence/ascend-M001-0.json",
        "raw_sha256": "bed5c42467084652ef7c08e667e0362e664474a39b0cf919b07432eda3b13875"
      },
      {
        "path": "support/evidence/ascend-M001-1.json",
        "raw_sha256": "f69b56059901f3123f50018ab57cb8d0d9cda0dfb377cdb85260f905f912fe5f"
      }
    ],
    "jittor_job": 19017,
    "framework_base": "b5e88da1d1f664c714e2feb7924cae15ad402ddb",
    "source_scope": "baseline32",
    "reference_backend": "native CPU exact math",
    "trace_fields": 44,
    "max_abs": 1.1920928955078125e-07,
    "fallback_count": 0,
    "publication_state": "uncommitted_candidate_not_public_pin",
    "source_manifest": {
      "path": "support/candidates/455e12b72b08c456b2cb6c88740b8ce69bf6e8336b4612aa7bfe5ee7b63b7d2e.json",
      "raw_sha256": "455e12b72b08c456b2cb6c88740b8ce69bf6e8336b4612aa7bfe5ee7b63b7d2e"
    }
  }
]
```

<a id="task-M002"></a>
## M002 · MLP tanh GELU, FP32

### Selection

```json
{
  "id": "M002",
  "kind": "core_model_contract",
  "sources": [
    {
      "path": "megatron/core/transformer/mlp.py",
      "sha256": "c9f6732c14ac46aaa86ef7b1b4331cbd79186785574e8e5429f720a2ba69e178"
    },
    {
      "path": "megatron/core/transformer/spec_utils.py",
      "sha256": "72adaee5d3606672481fc58ed35f6a1677db4923694753bc67d6cc0398426391"
    }
  ],
  "protocol": {
    "training_steps": 3,
    "recovered_step": "新建模型/优化器加载后复算第三步，不冒称新进程重启",
    "required_comparisons": [
      "输出",
      "loss",
      "每个参数梯度",
      "每个参数更新",
      "保存后的恢复续训"
    ],
    "parameter_tensors_per_rank": 4,
    "expected_trace_fields": 44,
    "optimizer_state_note": "通过恢复后的更新验证状态，未单独记录的内部字段不能冒称已逐元素比对"
  },
  "published_pin": {
    "cuda": "unverified",
    "rocm": "unverified",
    "ascend": "unverified"
  }
}
```

### Pinned-version results

| Device | Result |
| --- | --- |
| CUDA | Unverified |
| ROCm | Unverified |
| Ascend | Unverified |

### Candidate execution records

Measured with unmerged framework changes, before package initialization. Each record retains its actual reference backend.

| Device | Fields | Max abs error | Fallback | Source | Evidence |
| --- | ---: | ---: | ---: | --- | --- |
| cuda | 44 | 2.9802322387695312e-08 |0| [manifest](../support/candidates/bc45ceb88068adb6f345f4c56c957bb36c14eaaa5d7eeea1a3079491f590945a.json) | [review](../support/evidence/cuda-M002-0.json) |
| ascend | 44 | 2.9802322387695312e-08 |0| [manifest](../support/candidates/455e12b72b08c456b2cb6c88740b8ce69bf6e8336b4612aa7bfe5ee7b63b7d2e.json) | [review](../support/evidence/ascend-M002-0.json) |

```json
[
  {
    "task_id": "M002",
    "backend": "cuda",
    "status": "fully_verified_candidate",
    "evidence": [
      {
        "path": "support/evidence/cuda-M002-0.json",
        "raw_sha256": "64e14f95e8f972a8db89faf46aac7b7ed47c6349524c2f60c4397a66540ba5e9"
      }
    ],
    "jittor_job": 252184,
    "framework_base": "b5e88da1d1f664c714e2feb7924cae15ad402ddb",
    "source_scope": "CUDA fetch37",
    "reference_backend": "native CUDA",
    "trace_fields": 44,
    "max_abs": 2.9802322387695312e-08,
    "fallback_count": 0,
    "source_manifest": {
      "path": "support/candidates/bc45ceb88068adb6f345f4c56c957bb36c14eaaa5d7eeea1a3079491f590945a.json",
      "raw_sha256": "bc45ceb88068adb6f345f4c56c957bb36c14eaaa5d7eeea1a3079491f590945a"
    },
    "publication_state": "uncommitted_candidate_not_public_pin"
  },
  {
    "task_id": "M002",
    "backend": "ascend",
    "status": "fully_verified_candidate",
    "evidence": [
      {
        "path": "support/evidence/ascend-M002-0.json",
        "raw_sha256": "969c07846381ed49eaa2121c938e50db13fb6e3ee72163a65a3e7335d7d93b63"
      },
      {
        "path": "support/evidence/ascend-M002-1.json",
        "raw_sha256": "f69b56059901f3123f50018ab57cb8d0d9cda0dfb377cdb85260f905f912fe5f"
      }
    ],
    "jittor_job": 19017,
    "framework_base": "b5e88da1d1f664c714e2feb7924cae15ad402ddb",
    "source_scope": "baseline32",
    "reference_backend": "native NPU explicit tanh",
    "trace_fields": 44,
    "max_abs": 2.9802322387695312e-08,
    "fallback_count": 0,
    "publication_state": "uncommitted_candidate_not_public_pin",
    "source_manifest": {
      "path": "support/candidates/455e12b72b08c456b2cb6c88740b8ce69bf6e8336b4612aa7bfe5ee7b63b7d2e.json",
      "raw_sha256": "455e12b72b08c456b2cb6c88740b8ce69bf6e8336b4612aa7bfe5ee7b63b7d2e"
    }
  }
]
```

<a id="task-M003"></a>
## M003 · GPT LayerNorm, single device

### Selection

```json
{
  "id": "M003",
  "kind": "core_model_contract",
  "sources": [
    {
      "path": "megatron/core/models/gpt/gpt_model.py",
      "sha256": "7a01e95d37ecf0d8260ba55704db0665435ea1122cf5d0511b9eab4996c4e9f8"
    },
    {
      "path": "megatron/core/tensor_parallel/random.py",
      "sha256": "aa1d6677855864a7083b29f4af72b7d744e1ecaa1ae24756940a0773343ef36a"
    }
  ],
  "protocol": {
    "training_steps": 3,
    "recovered_step": "新建模型/优化器加载后复算第三步，不冒称新进程重启",
    "required_comparisons": [
      "输出",
      "loss",
      "每个参数梯度",
      "每个参数更新",
      "保存后的恢复续训"
    ],
    "parameter_tensors_per_rank": 29,
    "expected_trace_fields": 240,
    "optimizer_state_note": "通过恢复后的更新验证状态，未单独记录的内部字段不能冒称已逐元素比对"
  },
  "published_pin": {
    "cuda": "unverified",
    "rocm": "unverified",
    "ascend": "unverified"
  }
}
```

### Pinned-version results

| Device | Result |
| --- | --- |
| CUDA | Unverified |
| ROCm | Unverified |
| Ascend | Unverified |

### Candidate execution records

Measured with unmerged framework changes, before package initialization. Each record retains its actual reference backend.

| Device | Fields | Max abs error | Fallback | Source | Evidence |
| --- | ---: | ---: | ---: | --- | --- |
| cuda | 240 | 1.8440186977386475e-06 |0| [manifest](../support/candidates/455e12b72b08c456b2cb6c88740b8ce69bf6e8336b4612aa7bfe5ee7b63b7d2e.json) | [review](../support/evidence/cuda-M003-0.json) |
| ascend | 240 | 1.541338860988617e-06 |0| [manifest](../support/candidates/455e12b72b08c456b2cb6c88740b8ce69bf6e8336b4612aa7bfe5ee7b63b7d2e.json) | [review](../support/evidence/ascend-M003-0.json) |

```json
[
  {
    "task_id": "M003",
    "backend": "cuda",
    "status": "fully_verified_candidate",
    "evidence": [
      {
        "path": "support/evidence/cuda-M003-0.json",
        "raw_sha256": "73dbbe0633e754d069ae813089235115aa55c6c5c8cac2e589cc03804fed7c73"
      }
    ],
    "jittor_job": 251891,
    "framework_base": "b5e88da1d1f664c714e2feb7924cae15ad402ddb",
    "source_scope": "baseline32",
    "reference_backend": "native CUDA",
    "trace_fields": 240,
    "max_abs": 1.8440186977386475e-06,
    "fallback_count": 0,
    "publication_state": "uncommitted_candidate_not_public_pin",
    "strict_comparison_note": "原额外严格阈值 4 字段失败保留，默认 PyTorch FP32 240 字段全部通过",
    "source_manifest": {
      "path": "support/candidates/455e12b72b08c456b2cb6c88740b8ce69bf6e8336b4612aa7bfe5ee7b63b7d2e.json",
      "raw_sha256": "455e12b72b08c456b2cb6c88740b8ce69bf6e8336b4612aa7bfe5ee7b63b7d2e"
    }
  },
  {
    "task_id": "M003",
    "backend": "ascend",
    "status": "fully_verified_candidate",
    "evidence": [
      {
        "path": "support/evidence/ascend-M003-0.json",
        "raw_sha256": "338ae190a36ca76dc8a1cc2d20de57e6b4fea1c7eb4718c19bc21796153fdf5a"
      }
    ],
    "jittor_job": 19017,
    "framework_base": "b5e88da1d1f664c714e2feb7924cae15ad402ddb",
    "source_scope": "baseline32",
    "reference_backend": "native CUDA",
    "trace_fields": 240,
    "max_abs": 1.541338860988617e-06,
    "fallback_count": 0,
    "publication_state": "uncommitted_candidate_not_public_pin",
    "strict_comparison_note": "原额外严格阈值 4 字段失败保留，默认 PyTorch FP32 240 字段全部通过",
    "source_manifest": {
      "path": "support/candidates/455e12b72b08c456b2cb6c88740b8ce69bf6e8336b4612aa7bfe5ee7b63b7d2e.json",
      "raw_sha256": "455e12b72b08c456b2cb6c88740b8ce69bf6e8336b4612aa7bfe5ee7b63b7d2e"
    }
  }
]
```

<a id="task-M004"></a>
## M004 · GPT LayerNorm, TP2

### Selection

```json
{
  "id": "M004",
  "kind": "core_model_contract",
  "sources": [
    {
      "path": "megatron/core/models/gpt/gpt_model.py",
      "sha256": "7a01e95d37ecf0d8260ba55704db0665435ea1122cf5d0511b9eab4996c4e9f8"
    },
    {
      "path": "megatron/core/tensor_parallel/random.py",
      "sha256": "aa1d6677855864a7083b29f4af72b7d744e1ecaa1ae24756940a0773343ef36a"
    }
  ],
  "protocol": {
    "training_steps": 3,
    "recovered_step": "新建模型/优化器加载后复算第三步，不冒称新进程重启",
    "required_comparisons": [
      "输出",
      "loss",
      "每个参数梯度",
      "每个参数更新",
      "保存后的恢复续训"
    ],
    "parameter_tensors_per_rank": 29,
    "expected_trace_fields": 480,
    "optimizer_state_note": "通过恢复后的更新验证状态，未单独记录的内部字段不能冒称已逐元素比对"
  },
  "published_pin": {
    "cuda": "unverified",
    "rocm": "unverified",
    "ascend": "unverified"
  }
}
```

### Pinned-version results

| Device | Result |
| --- | --- |
| CUDA | Unverified |
| ROCm | Unverified |
| Ascend | Unverified |

### Candidate execution records

Measured with unmerged framework changes, before package initialization. Each record retains its actual reference backend.

| Device | Fields | Max abs error | Fallback | Source | Evidence |
| --- | ---: | ---: | ---: | --- | --- |
| cuda | 480 | 2.942979335784912e-07 |0| [manifest](../support/candidates/455e12b72b08c456b2cb6c88740b8ce69bf6e8336b4612aa7bfe5ee7b63b7d2e.json) | [review](../support/evidence/cuda-M004-0.json) |
| ascend | 480 | 5.308538675308228e-07 |0| [manifest](../support/candidates/0c4429f747364c21b2f7c08551550836efc5ee012cd8e81063392de494f867bf.json) | [review](../support/evidence/ascend-M004-0.json) |

```json
[
  {
    "task_id": "M004",
    "backend": "cuda",
    "status": "fully_verified_candidate",
    "evidence": [
      {
        "path": "support/evidence/cuda-M004-0.json",
        "raw_sha256": "f322ce8a6c5945acc7f25329f2b7f64f738cf9d5662925bef40183da789b93a7"
      }
    ],
    "jittor_job": 251927,
    "framework_base": "b5e88da1d1f664c714e2feb7924cae15ad402ddb",
    "source_scope": "baseline32",
    "reference_backend": "native CUDA",
    "trace_fields": 480,
    "max_abs": 2.942979335784912e-07,
    "fallback_count": 0,
    "publication_state": "uncommitted_candidate_not_public_pin",
    "source_manifest": {
      "path": "support/candidates/455e12b72b08c456b2cb6c88740b8ce69bf6e8336b4612aa7bfe5ee7b63b7d2e.json",
      "raw_sha256": "455e12b72b08c456b2cb6c88740b8ce69bf6e8336b4612aa7bfe5ee7b63b7d2e"
    }
  },
  {
    "task_id": "M004",
    "backend": "ascend",
    "status": "fully_verified_candidate",
    "evidence": [
      {
        "path": "support/evidence/ascend-M004-0.json",
        "raw_sha256": "0288f245578cba2f55a2c6e269ddc5893a5bdf0640bf5e76e2a318b76ad69641"
      }
    ],
    "jittor_job": 19067,
    "framework_base": "b5e88da1d1f664c714e2feb7924cae15ad402ddb",
    "source_scope": "Ascend fetch37",
    "reference_backend": "native CUDA",
    "trace_fields": 480,
    "max_abs": 5.308538675308228e-07,
    "fallback_count": 0,
    "publication_state": "uncommitted_candidate_not_public_pin",
    "source_manifest": {
      "path": "support/candidates/0c4429f747364c21b2f7c08551550836efc5ee012cd8e81063392de494f867bf.json",
      "raw_sha256": "0c4429f747364c21b2f7c08551550836efc5ee012cd8e81063392de494f867bf"
    }
  }
]
```

<a id="task-M005"></a>
## M005 · GPT TP2 full/uniform recomputation

### Selection

```json
{
  "id": "M005",
  "kind": "core_model_contract",
  "sources": [
    {
      "path": "megatron/core/models/gpt/gpt_model.py",
      "sha256": "7a01e95d37ecf0d8260ba55704db0665435ea1122cf5d0511b9eab4996c4e9f8"
    },
    {
      "path": "megatron/core/tensor_parallel/random.py",
      "sha256": "aa1d6677855864a7083b29f4af72b7d744e1ecaa1ae24756940a0773343ef36a"
    }
  ],
  "protocol": {
    "training_steps": 3,
    "recovered_step": "新建模型/优化器加载后复算第三步，不冒称新进程重启",
    "required_comparisons": [
      "输出",
      "loss",
      "每个参数梯度",
      "每个参数更新",
      "保存后的恢复续训"
    ],
    "parameter_tensors_per_rank": 29,
    "expected_trace_fields": 480,
    "optimizer_state_note": "通过恢复后的更新验证状态，未单独记录的内部字段不能冒称已逐元素比对"
  },
  "published_pin": {
    "cuda": "unverified",
    "rocm": "unverified",
    "ascend": "unverified"
  }
}
```

### Pinned-version results

| Device | Result |
| --- | --- |
| CUDA | Unverified |
| ROCm | Unverified |
| Ascend | Unverified |

### Candidate execution records

Measured with unmerged framework changes, before package initialization. Each record retains its actual reference backend.

| Device | Fields | Max abs error | Fallback | Source | Evidence |
| --- | ---: | ---: | ---: | --- | --- |
| cuda | 480 | 5.252659320831299e-07 |0| [manifest](../support/candidates/455e12b72b08c456b2cb6c88740b8ce69bf6e8336b4612aa7bfe5ee7b63b7d2e.json) | [review](../support/evidence/cuda-M005-0.json) |
| ascend | 480 | 5.308538675308228e-07 |0| [manifest](../support/candidates/8d81ee0b2ec07f972138741ee3e2e796068757762fb8a9e13fb97ecc0e6c97a6.json) | [review](../support/evidence/ascend-M005-0.json) |

```json
[
  {
    "task_id": "M005",
    "backend": "cuda",
    "status": "fully_verified_candidate",
    "evidence": [
      {
        "path": "support/evidence/cuda-M005-0.json",
        "raw_sha256": "6ac8b3ab9a6defa4aedcf8dd7cd61c57c821b6aa166ad816deb9ff16795fd47f"
      }
    ],
    "jittor_job": 251933,
    "framework_base": "b5e88da1d1f664c714e2feb7924cae15ad402ddb",
    "source_scope": "baseline32",
    "reference_backend": "native CUDA",
    "trace_fields": 480,
    "max_abs": 5.252659320831299e-07,
    "fallback_count": 0,
    "publication_state": "uncommitted_candidate_not_public_pin",
    "evidence_selector": {
      "mode": "full_uniform"
    },
    "source_manifest": {
      "path": "support/candidates/455e12b72b08c456b2cb6c88740b8ce69bf6e8336b4612aa7bfe5ee7b63b7d2e.json",
      "raw_sha256": "455e12b72b08c456b2cb6c88740b8ce69bf6e8336b4612aa7bfe5ee7b63b7d2e"
    }
  },
  {
    "task_id": "M005",
    "backend": "ascend",
    "status": "fully_verified_candidate",
    "evidence": [
      {
        "path": "support/evidence/ascend-M005-0.json",
        "raw_sha256": "bb5bf0fd4e518f4673e83611852f2fa9e82f881dd48dcb3f3d00269cf2187ef1"
      },
      {
        "path": "support/evidence/ascend-M005-1.json",
        "raw_sha256": "a9259cee71f1390d284b72c84d4c5d0a633dad2daf06e42816fa08ba1d787272"
      }
    ],
    "jittor_job": 19104,
    "framework_base": "b5e88da1d1f664c714e2feb7924cae15ad402ddb",
    "source_scope": "Ascend recompute39",
    "reference_backend": "native CUDA",
    "trace_fields": 480,
    "max_abs": 5.308538675308228e-07,
    "fallback_count": 0,
    "source_manifest": {
      "path": "support/candidates/8d81ee0b2ec07f972138741ee3e2e796068757762fb8a9e13fb97ecc0e6c97a6.json",
      "raw_sha256": "8d81ee0b2ec07f972138741ee3e2e796068757762fb8a9e13fb97ecc0e6c97a6"
    },
    "publication_state": "uncommitted_candidate_not_public_pin",
    "extra_strict_failed_fields": 0,
    "checkpoint_restore_max_abs": 0.0
  }
]
```

<a id="task-M006"></a>
## M006 · GPT TP2 full/block recomputation

### Selection

```json
{
  "id": "M006",
  "kind": "core_model_contract",
  "sources": [
    {
      "path": "megatron/core/models/gpt/gpt_model.py",
      "sha256": "7a01e95d37ecf0d8260ba55704db0665435ea1122cf5d0511b9eab4996c4e9f8"
    },
    {
      "path": "megatron/core/tensor_parallel/random.py",
      "sha256": "aa1d6677855864a7083b29f4af72b7d744e1ecaa1ae24756940a0773343ef36a"
    }
  ],
  "protocol": {
    "training_steps": 3,
    "recovered_step": "新建模型/优化器加载后复算第三步，不冒称新进程重启",
    "required_comparisons": [
      "输出",
      "loss",
      "每个参数梯度",
      "每个参数更新",
      "保存后的恢复续训"
    ],
    "parameter_tensors_per_rank": 29,
    "expected_trace_fields": 480,
    "optimizer_state_note": "通过恢复后的更新验证状态，未单独记录的内部字段不能冒称已逐元素比对"
  },
  "published_pin": {
    "cuda": "unverified",
    "rocm": "unverified",
    "ascend": "unverified"
  }
}
```

### Pinned-version results

| Device | Result |
| --- | --- |
| CUDA | Unverified |
| ROCm | Unverified |
| Ascend | Unverified |

### Candidate execution records

Measured with unmerged framework changes, before package initialization. Each record retains its actual reference backend.

| Device | Fields | Max abs error | Fallback | Source | Evidence |
| --- | ---: | ---: | ---: | --- | --- |
| cuda | 480 | 4.470348358154297e-07 |0| [manifest](../support/candidates/455e12b72b08c456b2cb6c88740b8ce69bf6e8336b4612aa7bfe5ee7b63b7d2e.json) | [review](../support/evidence/cuda-M006-0.json) |
| ascend | 480 | 5.308538675308228e-07 |0| [manifest](../support/candidates/8d81ee0b2ec07f972138741ee3e2e796068757762fb8a9e13fb97ecc0e6c97a6.json) | [review](../support/evidence/ascend-M006-0.json) |

```json
[
  {
    "task_id": "M006",
    "backend": "cuda",
    "status": "fully_verified_candidate",
    "evidence": [
      {
        "path": "support/evidence/cuda-M006-0.json",
        "raw_sha256": "6ac8b3ab9a6defa4aedcf8dd7cd61c57c821b6aa166ad816deb9ff16795fd47f"
      }
    ],
    "jittor_job": 251933,
    "framework_base": "b5e88da1d1f664c714e2feb7924cae15ad402ddb",
    "source_scope": "baseline32",
    "reference_backend": "native CUDA",
    "trace_fields": 480,
    "max_abs": 4.470348358154297e-07,
    "fallback_count": 0,
    "publication_state": "uncommitted_candidate_not_public_pin",
    "evidence_selector": {
      "mode": "full_block"
    },
    "source_manifest": {
      "path": "support/candidates/455e12b72b08c456b2cb6c88740b8ce69bf6e8336b4612aa7bfe5ee7b63b7d2e.json",
      "raw_sha256": "455e12b72b08c456b2cb6c88740b8ce69bf6e8336b4612aa7bfe5ee7b63b7d2e"
    }
  },
  {
    "task_id": "M006",
    "backend": "ascend",
    "status": "fully_verified_candidate",
    "evidence": [
      {
        "path": "support/evidence/ascend-M006-0.json",
        "raw_sha256": "911cbc3a0236f5d546931b9955e26186ac942907131ef058cfdafba918b316aa"
      },
      {
        "path": "support/evidence/ascend-M006-1.json",
        "raw_sha256": "a9259cee71f1390d284b72c84d4c5d0a633dad2daf06e42816fa08ba1d787272"
      }
    ],
    "jittor_job": 19104,
    "framework_base": "b5e88da1d1f664c714e2feb7924cae15ad402ddb",
    "source_scope": "Ascend recompute39",
    "reference_backend": "native CUDA",
    "trace_fields": 480,
    "max_abs": 5.308538675308228e-07,
    "fallback_count": 0,
    "source_manifest": {
      "path": "support/candidates/8d81ee0b2ec07f972138741ee3e2e796068757762fb8a9e13fb97ecc0e6c97a6.json",
      "raw_sha256": "8d81ee0b2ec07f972138741ee3e2e796068757762fb8a9e13fb97ecc0e6c97a6"
    },
    "publication_state": "uncommitted_candidate_not_public_pin",
    "extra_strict_failed_fields": 0,
    "checkpoint_restore_max_abs": 0.0
  }
]
```

<a id="task-M007"></a>
## M007 · GPT TP2 selective/core-attention recomputation

### Selection

```json
{
  "id": "M007",
  "kind": "core_model_contract",
  "sources": [
    {
      "path": "megatron/core/models/gpt/gpt_model.py",
      "sha256": "7a01e95d37ecf0d8260ba55704db0665435ea1122cf5d0511b9eab4996c4e9f8"
    },
    {
      "path": "megatron/core/tensor_parallel/random.py",
      "sha256": "aa1d6677855864a7083b29f4af72b7d744e1ecaa1ae24756940a0773343ef36a"
    }
  ],
  "protocol": {
    "training_steps": 3,
    "recovered_step": "新建模型/优化器加载后复算第三步，不冒称新进程重启",
    "required_comparisons": [
      "输出",
      "loss",
      "每个参数梯度",
      "每个参数更新",
      "保存后的恢复续训"
    ],
    "parameter_tensors_per_rank": 29,
    "expected_trace_fields": 480,
    "optimizer_state_note": "通过恢复后的更新验证状态，未单独记录的内部字段不能冒称已逐元素比对"
  },
  "published_pin": {
    "cuda": "unverified",
    "rocm": "unverified",
    "ascend": "unverified"
  }
}
```

### Pinned-version results

| Device | Result |
| --- | --- |
| CUDA | Unverified |
| ROCm | Unverified |
| Ascend | Unverified |

### Candidate execution records

Measured with unmerged framework changes, before package initialization. Each record retains its actual reference backend.

| Device | Fields | Max abs error | Fallback | Source | Evidence |
| --- | ---: | ---: | ---: | --- | --- |
| cuda | 480 | 3.296881914138794e-07 |0| [manifest](../support/candidates/455e12b72b08c456b2cb6c88740b8ce69bf6e8336b4612aa7bfe5ee7b63b7d2e.json) | [review](../support/evidence/cuda-M007-0.json) |
| ascend | 480 | 5.308538675308228e-07 |0| [manifest](../support/candidates/8d81ee0b2ec07f972138741ee3e2e796068757762fb8a9e13fb97ecc0e6c97a6.json) | [review](../support/evidence/ascend-M007-0.json) |

```json
[
  {
    "task_id": "M007",
    "backend": "cuda",
    "status": "fully_verified_candidate",
    "evidence": [
      {
        "path": "support/evidence/cuda-M007-0.json",
        "raw_sha256": "6ac8b3ab9a6defa4aedcf8dd7cd61c57c821b6aa166ad816deb9ff16795fd47f"
      }
    ],
    "jittor_job": 251933,
    "framework_base": "b5e88da1d1f664c714e2feb7924cae15ad402ddb",
    "source_scope": "baseline32",
    "reference_backend": "native CUDA",
    "trace_fields": 480,
    "max_abs": 3.296881914138794e-07,
    "fallback_count": 0,
    "publication_state": "uncommitted_candidate_not_public_pin",
    "evidence_selector": {
      "mode": "selective"
    },
    "source_manifest": {
      "path": "support/candidates/455e12b72b08c456b2cb6c88740b8ce69bf6e8336b4612aa7bfe5ee7b63b7d2e.json",
      "raw_sha256": "455e12b72b08c456b2cb6c88740b8ce69bf6e8336b4612aa7bfe5ee7b63b7d2e"
    }
  },
  {
    "task_id": "M007",
    "backend": "ascend",
    "status": "fully_verified_candidate",
    "evidence": [
      {
        "path": "support/evidence/ascend-M007-0.json",
        "raw_sha256": "3d9b7fc853cf41af6daf45b6bd21816382c9c2eb008f1a903fdc1a2e525d3bb6"
      },
      {
        "path": "support/evidence/ascend-M007-1.json",
        "raw_sha256": "a9259cee71f1390d284b72c84d4c5d0a633dad2daf06e42816fa08ba1d787272"
      }
    ],
    "jittor_job": 19104,
    "framework_base": "b5e88da1d1f664c714e2feb7924cae15ad402ddb",
    "source_scope": "Ascend recompute39",
    "reference_backend": "native CUDA",
    "trace_fields": 480,
    "max_abs": 5.308538675308228e-07,
    "fallback_count": 0,
    "source_manifest": {
      "path": "support/candidates/8d81ee0b2ec07f972138741ee3e2e796068757762fb8a9e13fb97ecc0e6c97a6.json",
      "raw_sha256": "8d81ee0b2ec07f972138741ee3e2e796068757762fb8a9e13fb97ecc0e6c97a6"
    },
    "publication_state": "uncommitted_candidate_not_public_pin",
    "extra_strict_failed_fields": 0,
    "checkpoint_restore_max_abs": 0.0
  }
]
```

<a id="task-M008"></a>
## M008 · GPT TP2 sharded saved activations

### Selection

```json
{
  "id": "M008",
  "kind": "core_model_contract",
  "sources": [
    {
      "path": "megatron/core/models/gpt/gpt_model.py",
      "sha256": "7a01e95d37ecf0d8260ba55704db0665435ea1122cf5d0511b9eab4996c4e9f8"
    },
    {
      "path": "megatron/core/tensor_parallel/random.py",
      "sha256": "aa1d6677855864a7083b29f4af72b7d744e1ecaa1ae24756940a0773343ef36a"
    }
  ],
  "protocol": {
    "training_steps": 3,
    "recovered_step": "新建模型/优化器加载后复算第三步，不冒称新进程重启",
    "required_comparisons": [
      "输出",
      "loss",
      "每个参数梯度",
      "每个参数更新",
      "保存后的恢复续训"
    ],
    "parameter_tensors_per_rank": 29,
    "expected_trace_fields": 480,
    "optimizer_state_note": "通过恢复后的更新验证状态，未单独记录的内部字段不能冒称已逐元素比对"
  },
  "published_pin": {
    "cuda": "unverified",
    "rocm": "unverified",
    "ascend": "unverified"
  }
}
```

### Pinned-version results

| Device | Result |
| --- | --- |
| CUDA | Unverified |
| ROCm | Unverified |
| Ascend | Unverified |

### Candidate execution records

Measured with unmerged framework changes, before package initialization. Each record retains its actual reference backend.

| Device | Fields | Max abs error | Fallback | Source | Evidence |
| --- | ---: | ---: | ---: | --- | --- |
| cuda | 480 | 4.842877388000488e-07 |0| [manifest](../support/candidates/bc45ceb88068adb6f345f4c56c957bb36c14eaaa5d7eeea1a3079491f590945a.json) | [review](../support/evidence/cuda-M008-0.json) |
| ascend | 480 | 5.308538675308228e-07 |0| [manifest](../support/candidates/8d81ee0b2ec07f972138741ee3e2e796068757762fb8a9e13fb97ecc0e6c97a6.json) | [review](../support/evidence/ascend-M008-0.json) |

```json
[
  {
    "task_id": "M008",
    "backend": "cuda",
    "status": "fully_verified_candidate",
    "evidence": [
      {
        "path": "support/evidence/cuda-M008-0.json",
        "raw_sha256": "6471d89f8c74539b1fc1494b148625c5a5e4c979a2fbbad35e990c1e79c8bb08"
      }
    ],
    "jittor_job": 252020,
    "framework_base": "b5e88da1d1f664c714e2feb7924cae15ad402ddb",
    "source_scope": "CUDA fetch37",
    "reference_backend": "native CUDA",
    "trace_fields": 480,
    "max_abs": 4.842877388000488e-07,
    "fallback_count": 0,
    "publication_state": "uncommitted_candidate_not_public_pin",
    "source_manifest": {
      "path": "support/candidates/bc45ceb88068adb6f345f4c56c957bb36c14eaaa5d7eeea1a3079491f590945a.json",
      "raw_sha256": "bc45ceb88068adb6f345f4c56c957bb36c14eaaa5d7eeea1a3079491f590945a"
    }
  },
  {
    "task_id": "M008",
    "backend": "ascend",
    "status": "fully_verified_candidate",
    "evidence": [
      {
        "path": "support/evidence/ascend-M008-0.json",
        "raw_sha256": "d7756a38265a1c074e88f36cdaabde1b1570b2568da6fd69876faa9652c5a071"
      },
      {
        "path": "support/evidence/ascend-M008-1.json",
        "raw_sha256": "a9259cee71f1390d284b72c84d4c5d0a633dad2daf06e42816fa08ba1d787272"
      }
    ],
    "jittor_job": 19104,
    "framework_base": "b5e88da1d1f664c714e2feb7924cae15ad402ddb",
    "source_scope": "Ascend recompute39",
    "reference_backend": "native CUDA",
    "trace_fields": 480,
    "max_abs": 5.308538675308228e-07,
    "fallback_count": 0,
    "source_manifest": {
      "path": "support/candidates/8d81ee0b2ec07f972138741ee3e2e796068757762fb8a9e13fb97ecc0e6c97a6.json",
      "raw_sha256": "8d81ee0b2ec07f972138741ee3e2e796068757762fb8a9e13fb97ecc0e6c97a6"
    },
    "publication_state": "uncommitted_candidate_not_public_pin",
    "extra_strict_failed_fields": 0,
    "checkpoint_restore_max_abs": 0.0
  }
]
```
