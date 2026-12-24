## parse benchmark: style_seqs_blck_outer1000_inner1000

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-style_seqs_blck_outer1000_inner1000-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-style_seqs_blck_outer1000_inner1000-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: style_seqs_blck_outer1000_inner1000

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-style_seqs_blck_outer1000_inner1000-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-style_seqs_blck_outer1000_inner1000-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_seqs_blck_outer1000_inner1000: MB/s](./ryml-bm-parse-style_seqs_blck_outer1000_inner1000-all-mega_bytes_per_second.png)](./ryml-bm-parse-style_seqs_blck_outer1000_inner1000-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_seqs_blck_outer1000_inner1000: CPU time](./ryml-bm-parse-style_seqs_blck_outer1000_inner1000-all-cpu_time_ms.png)](./ryml-bm-parse-style_seqs_blck_outer1000_inner1000-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                     parse benchmark: style_seqs_blck_outer1000_inner1000                                    |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  166.06 |  30.21x | 2921.32% |         47.51 |       0.03x |     -96.69% |
| ryml_yaml_ievt_resize_inplace_nofilter           |   89.68 |  16.32x | 1531.74% |         87.98 |       0.06x |     -93.87% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  166.59 |  30.31x | 2930.96% |         47.36 |       0.03x |     -96.70% |
| ryml_yaml_ievt_resize_inplace_reuse              |  161.73 |  29.42x | 2842.49% |         48.79 |       0.03x |     -96.60% |
| ryml_yaml_ievt_resize_inplace_reserve            |  160.85 |  29.27x | 2826.63% |         49.05 |       0.03x |     -96.58% |
| ryml_yaml_ievt_resize_inplace                    |   89.39 |  16.26x | 1526.31% |         88.27 |       0.06x |     -93.85% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  177.46 |  32.29x | 3128.71% |         44.46 |       0.03x |     -96.90% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |   61.83 |  11.25x | 1025.04% |        127.60 |       0.09x |     -91.11% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  177.05 |  32.21x | 3121.33% |         44.56 |       0.03x |     -96.90% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  177.56 |  32.31x | 3130.55% |         44.44 |       0.03x |     -96.90% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  177.30 |  32.26x | 3125.77% |         44.50 |       0.03x |     -96.90% |
| ryml_yaml_ievt_noresize_inplace                  |   88.89 |  16.17x | 1517.38% |         88.76 |       0.06x |     -93.82% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  120.14 |  21.86x | 2085.78% |         65.68 |       0.05x |     -95.42% |
| ryml_yaml_tree_inplace_nofilter                  |   89.52 |  16.29x | 1528.83% |         88.13 |       0.06x |     -93.86% |
| ryml_yaml_tree_inplace_reuse_reserve             |  147.76 |  26.88x | 2588.41% |         53.40 |       0.04x |     -96.28% |
| ryml_yaml_tree_inplace_reuse                     |  147.73 |  26.88x | 2587.86% |         53.41 |       0.04x |     -96.28% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  147.17 |  26.78x | 2577.58% |         53.61 |       0.04x |     -96.27% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  146.70 |  26.69x | 2569.18% |         53.78 |       0.04x |     -96.25% |
| ryml_yaml_tree_inplace_reserve                   |  120.68 |  21.96x | 2095.70% |         65.38 |       0.05x |     -95.45% |
| ryml_yaml_tree_inplace                           |   89.42 |  16.27x | 1526.90% |         88.24 |       0.06x |     -93.85% |
| ryml_yaml_tree_arena_nofilter_reserve            |  118.99 |  21.65x | 2064.96% |         66.31 |       0.05x |     -95.38% |
| ryml_yaml_tree_arena_nofilter                    |   88.23 |  16.05x | 1505.25% |         89.43 |       0.06x |     -93.77% |
| ryml_yaml_tree_arena_reuse_reserve               |  145.17 |  26.41x | 2541.29% |         54.35 |       0.04x |     -96.21% |
| ryml_yaml_tree_arena_reuse                       |  145.46 |  26.47x | 2546.61% |         54.24 |       0.04x |     -96.22% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  145.51 |  26.47x | 2547.42% |         54.22 |       0.04x |     -96.22% |
| ryml_yaml_tree_arena_reuse_nofilter              |   88.25 |  16.06x | 1505.63% |         89.41 |       0.06x |     -93.77% |
| ryml_yaml_tree_arena_reserve                     |  119.03 |  21.66x | 2065.73% |         66.28 |       0.05x |     -95.38% |
| ryml_yaml_tree_arena                             |   88.22 |  16.05x | 1505.18% |         89.43 |       0.06x |     -93.77% |
| libyaml_arena                                    |   35.21 |   6.41x |  540.55% |        224.11 |       0.16x |     -84.39% |
| libyaml_arena_reuse                              |   57.21 |  10.41x |  940.93% |        137.91 |       0.10x |     -90.39% |
| libfyaml_arena                                   |   28.06 |   5.11x |  410.62% |        281.14 |       0.20x |     -80.42% |
| yamlcpp_arena                                    |    5.50 |   1.00x |    0.00% |       1435.54 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

