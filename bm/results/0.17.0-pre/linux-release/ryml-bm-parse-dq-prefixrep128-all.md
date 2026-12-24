## parse benchmark: dq-prefixrep128

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-dq-prefixrep128-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-dq-prefixrep128-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: dq-prefixrep128

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-dq-prefixrep128-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-dq-prefixrep128-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dq-prefixrep128: MB/s](./ryml-bm-parse-dq-prefixrep128-all-mega_bytes_per_second.png)](./ryml-bm-parse-dq-prefixrep128-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dq-prefixrep128: CPU time](./ryml-bm-parse-dq-prefixrep128-all-cpu_time_ms.png)](./ryml-bm-parse-dq-prefixrep128-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                               parse benchmark: dq-prefixrep128                                              |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   | 1114.86 |  44.40x | 4340.25% |          0.66 |       0.02x |     -97.75% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  560.89 |  22.34x | 2133.89% |          1.30 |       0.04x |     -95.52% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     | 1122.24 |  44.70x | 4369.62% |          0.65 |       0.02x |     -97.76% |
| ryml_yaml_ievt_resize_inplace_reuse              |  347.65 |  13.85x | 1284.62% |          2.10 |       0.07x |     -92.78% |
| ryml_yaml_ievt_resize_inplace_reserve            |  345.71 |  13.77x | 1276.90% |          2.12 |       0.07x |     -92.74% |
| ryml_yaml_ievt_resize_inplace                    |  174.34 |   6.94x |  594.37% |          4.20 |       0.14x |     -85.60% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  898.05 |  35.77x | 3476.71% |          0.81 |       0.03x |     -97.20% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  299.99 |  11.95x | 1094.79% |          2.44 |       0.08x |     -91.63% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  895.98 |  35.68x | 3468.50% |          0.82 |       0.03x |     -97.20% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  284.63 |  11.34x | 1033.60% |          2.57 |       0.09x |     -91.18% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  286.20 |  11.40x | 1039.86% |          2.56 |       0.09x |     -91.23% |
| ryml_yaml_ievt_noresize_inplace                  |  143.13 |   5.70x |  470.04% |          5.11 |       0.18x |     -82.46% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  883.21 |  35.18x | 3417.61% |          0.83 |       0.03x |     -97.16% |
| ryml_yaml_tree_inplace_nofilter                  |  882.27 |  35.14x | 3413.88% |          0.83 |       0.03x |     -97.15% |
| ryml_yaml_tree_inplace_reuse_reserve             |  287.43 |  11.45x | 1044.78% |          2.54 |       0.09x |     -91.26% |
| ryml_yaml_tree_inplace_reuse                     |  285.75 |  11.38x | 1038.06% |          2.56 |       0.09x |     -91.21% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  884.78 |  35.24x | 3423.87% |          0.83 |       0.03x |     -97.16% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  882.13 |  35.13x | 3413.33% |          0.83 |       0.03x |     -97.15% |
| ryml_yaml_tree_inplace_reserve                   |  286.58 |  11.41x | 1041.39% |          2.55 |       0.09x |     -91.24% |
| ryml_yaml_tree_inplace                           |  286.07 |  11.39x | 1039.34% |          2.56 |       0.09x |     -91.22% |
| ryml_yaml_tree_arena_nofilter_reserve            |  848.68 |  33.80x | 3280.11% |          0.86 |       0.03x |     -97.04% |
| ryml_yaml_tree_arena_nofilter                    |  847.43 |  33.75x | 3275.13% |          0.86 |       0.03x |     -97.04% |
| ryml_yaml_tree_arena_reuse_reserve               |  283.54 |  11.29x | 1029.27% |          2.58 |       0.09x |     -91.14% |
| ryml_yaml_tree_arena_reuse                       |  283.16 |  11.28x | 1027.75% |          2.58 |       0.09x |     -91.13% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  845.66 |  33.68x | 3268.05% |          0.86 |       0.03x |     -97.03% |
| ryml_yaml_tree_arena_reuse_nofilter              |  848.09 |  33.78x | 3277.73% |          0.86 |       0.03x |     -97.04% |
| ryml_yaml_tree_arena_reserve                     |  283.78 |  11.30x | 1030.22% |          2.58 |       0.09x |     -91.15% |
| ryml_yaml_tree_arena                             |  282.81 |  11.26x | 1026.38% |          2.59 |       0.09x |     -91.12% |
| libyaml_arena                                    |  224.98 |   8.96x |  796.04% |          3.25 |       0.11x |     -88.84% |
| libyaml_arena_reuse                              |  224.03 |   8.92x |  792.27% |          3.27 |       0.11x |     -88.79% |
| libfyaml_arena                                   |  117.40 |   4.68x |  367.56% |          6.23 |       0.21x |     -78.61% |
| yamlcpp_arena                                    |   25.11 |   1.00x |    0.00% |         29.13 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

