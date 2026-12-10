# Repository rules

- Own Megatron Core integration, version guards, official source snapshots and validation records.
- General computation and public Torch fixes belong in Jittor/jittor:2.0-refactor as separate task PRs.
- Synchronize main before editing. Preserve local work and frozen evidence; never stash/reset/add-A.
- Importing jittor_megatron_core must not import runtimes or activate patches. Registration is version-guarded and required failures propagate.
- Keep upstream bytes and licenses unchanged. Keep models, datasets, logs and caches outside this repository.
- support/tasks.json owns order and bilingual names. Unit tests are one parent with109 child modules.
- The v3 catalog has11 official tasks per measured backend: one unit suite and ten training entries. Custom acceptance recipes are excluded by user request; prior evidence is archived outside the checkout.
- Candidate hardware results retain source hashes and do not grant released-pin support. Never replace unverified pin states with candidate pass counts.
- Generate paired support/validation pages with tools/support_matrix.py --update; do not edit generated pages manually.
- Run upstream_inventory.py, support_matrix.py, run_host_tests.py and wheel/sdist checks before publication.
- Commit only explicit task files; use concise Chinese messages. Initial publication to main is authorized; subsequent work uses task branches and PRs.
