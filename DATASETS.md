# Exact files to provide

No external dataset is required for the CPU analytic correctness tests. For the proposed GPU training validation, place these **three regular user-owned files** under the new project:

| File | Destination | Required content |
|---|---|---|
| train.csv | data/incoming/two_slot_v1/train.csv | Exactly 4,096 development training rows, plus header. |
| validation.csv | data/incoming/two_slot_v1/validation.csv | Exactly 4,096 separate development validation rows, plus header. |
| dataset.json | data/incoming/two_slot_v1/dataset.json | Metadata following configs/dataset.example.json; replace its descriptive placeholders. |

Both CSV files have exactly this header and column order:

```csv
sample_id,z0,z1
train_000001,0,1
train_000002,1,0
```

These two rows are schema examples, not a dataset or a requirement to follow the anti-correlation distribution. `sample_id` must be nonempty and unique across both files. `z0` and `z1` are integer category labels 0–16 for the two fixed slots, with 16 reserved for **absent**, not unseen. Labels 0–15 need explicit meanings or `unused` entries in dataset.json. The intended slot ordering, identity/role meanings and label mapping must be supplied; the code does not infer them. The target is an unconditional joint distribution over these labels, with no image or history input.

Use fresh, separately identified development data. Do not supply original Fir registered data, unfinished-tier outputs, a sealed/holdout set or a renamed test set. No test.csv is requested or loaded. `split_provenance` should explain the unit of splitting and how leakage was avoided; distinct IDs alone do not establish independent trajectories. Common label values may of course repeat across samples.

The example manifest is **a template outside the incoming directory**, not a fabricated dataset. It declares `implementation=qiwm_nibi_new`, `purpose=development_only`, `contains_fir_registered_data=false`, d=17, two slots, absent=16, row counts, slot names and all 17 label meanings. Replace the provenance/meaning fields truthfully before use. Files are hashed for each run; symlinked inputs, reused IDs, wrong labels and inconsistent counts are rejected.

```bash
cd quantum-latent-space-world-models
source .venv/bin/activate
python -m qiwm_nibi.check_data data/incoming/two_slot_v1
```

If the dataset is raw images, continuous trajectories or unlabeled features, these CSVs cannot be invented from it. Supply a documented category/slot extraction rule or select a different specified experiment first. No raw-image reader or learned discretization is silently added. No transfer tool or network download is used by this project.
