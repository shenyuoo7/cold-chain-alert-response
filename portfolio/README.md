# Portfolio extension

Synthetic ThingsBoard telemetry uses {ts,values} items. Run to generate expected alarm events. Acceptance criteria: 8 C held for 120 seconds opens an alert; a healthy sample clears it; no sample for 180 seconds opens an offline event. Compare this output with the CE trial rules before deployment.

Run from the repository root: `python portfolio/coldroom_acceptance.py`

Upstream: https://github.com/thingsboard/thingsboard

Baseline: `490482cdd140267b265c765c182aa0ef200b11bc`
