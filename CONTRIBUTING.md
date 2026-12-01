# Development guide

Start with the [developer handoff](docs/DEVELOPER_GUIDE.md), then install the
editable package and run the CPU suite from the repository root:

```bash
python -m pip install -e '.[dev]'
python -m pytest -q
```

Keep changes to the reusable package separate from changes to historical studies.
Add a focused test when changing numerical behavior, input validation, or a public
interface. Preserve explicit failures rather than silently normalizing invalid
states or substituting a different device.

For a new experiment, document its hypothesis, classical controls, data splits,
metrics, stopping criteria, and resource requirements before interpreting results.
Use a new study directory; retain the original protocols and negative findings.

Pull requests should explain the change and how it was checked. Commit messages
should be a single sentence of no more than 20 words. Keep data, credentials,
checkpoints, virtual environments, and generated run directories out of Git.

The automated workflow checks the core CPU package, the analytic example, and
distribution building. It does not run cluster jobs or reproduce historical
research experiments.
