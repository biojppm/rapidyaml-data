## parse benchmark: invPositions

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-invPositions-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-invPositions-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: invPositions

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-invPositions-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-invPositions-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-invPositions: MB/s](./ryml-bm-parse-invPositions-all-mega_bytes_per_second.png)](./ryml-bm-parse-invPositions-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-invPositions: CPU time](./ryml-bm-parse-invPositions-all-cpu_time_ms.png)](./ryml-bm-parse-invPositions-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                parse benchmark: invPositions                                                |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  188.27 |  30.79x | 2978.81% |        237.18 |       0.03x |     -96.75% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  112.84 |  18.45x | 1745.27% |        395.74 |       0.05x |     -94.58% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  188.05 |  30.75x | 2975.25% |        237.46 |       0.03x |     -96.75% |
| ryml_yaml_ievt_resize_inplace_reuse              |  188.57 |  30.84x | 2983.78% |        236.80 |       0.03x |     -96.76% |
| ryml_yaml_ievt_resize_inplace_reserve            |  188.18 |  30.77x | 2977.40% |        237.29 |       0.03x |     -96.75% |
| ryml_yaml_ievt_resize_inplace                    |  112.81 |  18.45x | 1744.76% |        395.85 |       0.05x |     -94.58% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  204.55 |  33.45x | 3245.05% |        218.30 |       0.03x |     -97.01% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |   80.49 |  13.16x | 1216.27% |        554.78 |       0.08x |     -92.40% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  204.83 |  33.50x | 3249.71% |        218.00 |       0.03x |     -97.01% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  204.86 |  33.50x | 3250.24% |        217.97 |       0.03x |     -97.02% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  204.17 |  33.39x | 3238.82% |        218.71 |       0.03x |     -97.00% |
| ryml_yaml_ievt_noresize_inplace                  |  102.58 |  16.78x | 1577.57% |        435.30 |       0.06x |     -94.04% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  183.41 |  29.99x | 2899.40% |        243.46 |       0.03x |     -96.67% |
| ryml_yaml_tree_inplace_nofilter                  |  171.20 |  28.00x | 2699.65% |        260.83 |       0.04x |     -96.43% |
| ryml_yaml_tree_inplace_reuse_reserve             |  184.61 |  30.19x | 2919.01% |        241.88 |       0.03x |     -96.69% |
| ryml_yaml_tree_inplace_reuse                     |  184.54 |  30.18x | 2917.90% |        241.97 |       0.03x |     -96.69% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  184.80 |  30.22x | 2922.20% |        241.63 |       0.03x |     -96.69% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  184.40 |  30.16x | 2915.64% |        242.15 |       0.03x |     -96.68% |
| ryml_yaml_tree_inplace_reserve                   |  172.81 |  28.26x | 2726.09% |        258.39 |       0.04x |     -96.46% |
| ryml_yaml_tree_inplace                           |  151.69 |  24.81x | 2380.68% |        294.37 |       0.04x |     -95.97% |
| ryml_yaml_tree_arena_nofilter_reserve            |  162.50 |  26.58x | 2557.52% |        274.78 |       0.04x |     -96.24% |
| ryml_yaml_tree_arena_nofilter                    |  142.36 |  23.28x | 2228.12% |        313.66 |       0.04x |     -95.70% |
| ryml_yaml_tree_arena_reuse_reserve               |  181.18 |  29.63x | 2862.94% |        246.46 |       0.03x |     -96.62% |
| ryml_yaml_tree_arena_reuse                       |  181.12 |  29.62x | 2861.96% |        246.54 |       0.03x |     -96.62% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  181.29 |  29.65x | 2864.73% |        246.31 |       0.03x |     -96.63% |
| ryml_yaml_tree_arena_reuse_nofilter              |  137.90 |  22.55x | 2155.20% |        323.80 |       0.04x |     -95.57% |
| ryml_yaml_tree_arena_reserve                     |  162.45 |  26.57x | 2556.66% |        274.87 |       0.04x |     -96.24% |
| ryml_yaml_tree_arena                             |  138.79 |  22.70x | 2169.77% |        321.72 |       0.04x |     -95.59% |
| libyaml_arena                                    |   40.54 |   6.63x |  562.99% |       1101.43 |       0.15x |     -84.92% |
| libyaml_arena_reuse                              |   42.41 |   6.94x |  593.63% |       1052.78 |       0.14x |     -85.58% |
| libfyaml_arena                                   |   20.14 |   3.29x |  229.40% |       2216.89 |       0.30x |     -69.64% |
| yamlcpp_arena                                    |    6.11 |   1.00x |    0.00% |       7302.41 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

