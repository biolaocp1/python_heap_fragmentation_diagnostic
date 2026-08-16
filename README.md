# Python Heap Fragmentation Diagnostic

Accelerated long-running stress harness that simulates 14 days of allocator behavior and distinguishes:
- stable fixed-size churn
- genuine live-object leak
- large-object churn
- mixed-size churn with sparse long-lived survivors

The fragmentation signature is intentionally stricter than RSS growth alone:
- live bytes stay roughly flat
- allocator committed bytes increase
- free space retained inside committed allocator capacity increases
- fragmentation ratio rises
- RSS rises because allocator pages stay resident
- latency degrades in parallel

The controlled reproducing pattern is mixed-size churn with sparse survivors that pin otherwise mostly-free arenas/pages.

Run:
python fragmentation_diag.py --days 14 --steps-per-day 24 --out diagnostic_output
pytest -q

Production confirmation:
Collect allocator-native statistics from glibc malloc_info()/mallinfo2() or jemalloc, plus tracemalloc/Memray and /proc/<pid>/smaps_rollup. Flat Python-live bytes with rising committed/free-inside allocator capacity is much stronger evidence of fragmentation than RSS alone. Native-extension retention can otherwise look similar.

Mitigations to evaluate if confirmed:
- reduce mixed-size churn
- reuse buffers on hot paths
- isolate large transient allocations
- consider jemalloc/mimalloc
- use worker recycling only as containment, not as the root fix
