## parse benchmark: dq-prefixrep

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-dq-prefixrep-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-dq-prefixrep-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: dq-prefixrep

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-dq-prefixrep-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-dq-prefixrep-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dq-prefixrep: MB/s](./ryml-bm-parse-dq-prefixrep-all-mega_bytes_per_second.png)](./ryml-bm-parse-dq-prefixrep-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dq-prefixrep: CPU time](./ryml-bm-parse-dq-prefixrep-all-cpu_time_ms.png)](./ryml-bm-parse-dq-prefixrep-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                parse benchmark: dq-prefixrep                                                |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   | 1001.83 |  40.82x | 3981.93% |          0.74 |       0.02x |     -97.55% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  503.76 |  20.53x | 1952.54% |          1.48 |       0.05x |     -95.13% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  998.11 |  40.67x | 3966.78% |          0.75 |       0.02x |     -97.54% |
| ryml_yaml_ievt_resize_inplace_reuse              |  288.10 |  11.74x | 1073.86% |          2.59 |       0.09x |     -91.48% |
| ryml_yaml_ievt_resize_inplace_reserve            |  291.19 |  11.86x | 1086.44% |          2.56 |       0.08x |     -91.57% |
| ryml_yaml_ievt_resize_inplace                    |  143.71 |   5.86x |  485.53% |          5.19 |       0.17x |     -82.92% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  889.69 |  36.25x | 3525.00% |          0.84 |       0.03x |     -97.24% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  297.39 |  12.12x | 1111.69% |          2.51 |       0.08x |     -91.75% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  900.35 |  36.68x | 3568.45% |          0.83 |       0.03x |     -97.27% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  259.43 |  10.57x |  957.05% |          2.88 |       0.09x |     -90.54% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  252.41 |  10.28x |  928.44% |          2.96 |       0.10x |     -90.28% |
| ryml_yaml_ievt_noresize_inplace                  |  126.37 |   5.15x |  414.88% |          5.90 |       0.19x |     -80.58% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  888.46 |  36.20x | 3520.01% |          0.84 |       0.03x |     -97.24% |
| ryml_yaml_tree_inplace_nofilter                  |  886.14 |  36.11x | 3510.54% |          0.84 |       0.03x |     -97.23% |
| ryml_yaml_tree_inplace_reuse_reserve             |  259.85 |  10.59x |  958.77% |          2.87 |       0.09x |     -90.56% |
| ryml_yaml_tree_inplace_reuse                     |  263.55 |  10.74x |  973.84% |          2.83 |       0.09x |     -90.69% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  888.61 |  36.21x | 3520.61% |          0.84 |       0.03x |     -97.24% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  867.87 |  35.36x | 3436.11% |          0.86 |       0.03x |     -97.17% |
| ryml_yaml_tree_inplace_reserve                   |  263.42 |  10.73x |  973.28% |          2.83 |       0.09x |     -90.68% |
| ryml_yaml_tree_inplace                           |  264.93 |  10.79x |  979.45% |          2.82 |       0.09x |     -90.74% |
| ryml_yaml_tree_arena_nofilter_reserve            |  863.30 |  35.17x | 3417.48% |          0.86 |       0.03x |     -97.16% |
| ryml_yaml_tree_arena_nofilter                    |  863.61 |  35.19x | 3418.76% |          0.86 |       0.03x |     -97.16% |
| ryml_yaml_tree_arena_reuse_reserve               |  262.47 |  10.69x |  969.44% |          2.84 |       0.09x |     -90.65% |
| ryml_yaml_tree_arena_reuse                       |  261.05 |  10.64x |  963.65% |          2.86 |       0.09x |     -90.60% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  864.21 |  35.21x | 3421.19% |          0.86 |       0.03x |     -97.16% |
| ryml_yaml_tree_arena_reuse_nofilter              |  864.75 |  35.23x | 3423.38% |          0.86 |       0.03x |     -97.16% |
| ryml_yaml_tree_arena_reserve                     |  261.51 |  10.66x |  965.52% |          2.85 |       0.09x |     -90.61% |
| ryml_yaml_tree_arena                             |  261.77 |  10.67x |  966.57% |          2.85 |       0.09x |     -90.62% |
| libyaml_arena                                    |  207.09 |   8.44x |  743.78% |          3.60 |       0.12x |     -88.15% |
| libyaml_arena_reuse                              |  205.42 |   8.37x |  736.96% |          3.63 |       0.12x |     -88.05% |
| libfyaml_arena                                   |  114.71 |   4.67x |  367.39% |          6.50 |       0.21x |     -78.60% |
| yamlcpp_arena                                    |   24.54 |   1.00x |    0.00% |         30.39 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

