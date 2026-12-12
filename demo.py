def run(choice):
    samples = {"passing": {"functional_pass_rate": 1.0, "critical_findings": 0, "p95_ms": 120}, "failing": {"functional_pass_rate": .92, "critical_findings": 1, "p95_ms": 420}}
    if choice not in samples: raise ValueError("Unknown scenario")
    d = samples[choice]
    checks = {"functional": d["functional_pass_rate"] >= .98, "security": d["critical_findings"] == 0, "latency": d["p95_ms"] <= 250}
    return {"sample_metrics": d, "checks": checks, "decision": "PASS" if all(checks.values()) else "BLOCK", "note": "Input metrics are fictional, not measured benchmarks."}
