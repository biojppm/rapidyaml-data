## parse benchmark: style_seqs_flow_outer1000_inner100

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-style_seqs_flow_outer1000_inner100-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-style_seqs_flow_outer1000_inner100-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: style_seqs_flow_outer1000_inner100

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-style_seqs_flow_outer1000_inner100-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-style_seqs_flow_outer1000_inner100-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_seqs_flow_outer1000_inner100: MB/s](./ryml-bm-parse-style_seqs_flow_outer1000_inner100-all-mega_bytes_per_second.png)](./ryml-bm-parse-style_seqs_flow_outer1000_inner100-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_seqs_flow_outer1000_inner100: CPU time](./ryml-bm-parse-style_seqs_flow_outer1000_inner100-all-cpu_time_ms.png)](./ryml-bm-parse-style_seqs_flow_outer1000_inner100-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                     parse benchmark: style_seqs_flow_outer1000_inner100                                     |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  141.27 |  38.66x | 3765.93% |          2.78 |       0.03x |     -97.41% |
| ryml_yaml_ievt_resize_inplace_nofilter           |   73.97 |  20.24x | 1924.05% |          5.31 |       0.05x |     -95.06% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  140.45 |  38.43x | 3743.49% |          2.80 |       0.03x |     -97.40% |
| ryml_yaml_ievt_resize_inplace_reuse              |  139.07 |  38.06x | 3705.66% |          2.83 |       0.03x |     -97.37% |
| ryml_yaml_ievt_resize_inplace_reserve            |  132.38 |  36.23x | 3522.59% |          2.97 |       0.03x |     -97.24% |
| ryml_yaml_ievt_resize_inplace                    |   73.06 |  19.99x | 1899.32% |          5.38 |       0.05x |     -95.00% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  153.20 |  41.92x | 4092.24% |          2.57 |       0.02x |     -97.61% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |   51.92 |  14.21x | 1320.83% |          7.57 |       0.07x |     -92.96% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  153.36 |  41.97x | 4096.69% |          2.56 |       0.02x |     -97.62% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  152.57 |  41.75x | 4075.08% |          2.58 |       0.02x |     -97.60% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  153.30 |  41.95x | 4095.06% |          2.56 |       0.02x |     -97.62% |
| ryml_yaml_ievt_noresize_inplace                  |   78.46 |  21.47x | 2046.95% |          5.01 |       0.05x |     -95.34% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  117.72 |  32.21x | 3121.45% |          3.34 |       0.03x |     -96.90% |
| ryml_yaml_tree_inplace_nofilter                  |  118.47 |  32.42x | 3141.90% |          3.32 |       0.03x |     -96.92% |
| ryml_yaml_tree_inplace_reuse_reserve             |  118.34 |  32.38x | 3138.41% |          3.32 |       0.03x |     -96.91% |
| ryml_yaml_tree_inplace_reuse                     |  118.25 |  32.36x | 3135.85% |          3.32 |       0.03x |     -96.91% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  117.12 |  32.05x | 3104.88% |          3.36 |       0.03x |     -96.88% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  116.75 |  31.95x | 3094.85% |          3.37 |       0.03x |     -96.87% |
| ryml_yaml_tree_inplace_reserve                   |  118.64 |  32.47x | 3146.56% |          3.31 |       0.03x |     -96.92% |
| ryml_yaml_tree_inplace                           |  118.53 |  32.44x | 3143.61% |          3.32 |       0.03x |     -96.92% |
| ryml_yaml_tree_arena_nofilter_reserve            |  117.47 |  32.15x | 3114.59% |          3.35 |       0.03x |     -96.89% |
| ryml_yaml_tree_arena_nofilter                    |  117.73 |  32.22x | 3121.77% |          3.34 |       0.03x |     -96.90% |
| ryml_yaml_tree_arena_reuse_reserve               |  117.15 |  32.06x | 3105.69% |          3.35 |       0.03x |     -96.88% |
| ryml_yaml_tree_arena_reuse                       |  117.42 |  32.13x | 3113.08% |          3.35 |       0.03x |     -96.89% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  116.08 |  31.77x | 3076.51% |          3.39 |       0.03x |     -96.85% |
| ryml_yaml_tree_arena_reuse_nofilter              |  116.36 |  31.84x | 3084.14% |          3.38 |       0.03x |     -96.86% |
| ryml_yaml_tree_arena_reserve                     |  115.95 |  31.73x | 3073.04% |          3.39 |       0.03x |     -96.85% |
| ryml_yaml_tree_arena                             |  117.97 |  32.28x | 3128.33% |          3.33 |       0.03x |     -96.90% |
| libyaml_arena                                    |   23.89 |   6.54x |  553.78% |         16.45 |       0.15x |     -84.70% |
| libyaml_arena_reuse                              |   26.90 |   7.36x |  636.02% |         14.61 |       0.14x |     -86.41% |
| libfyaml_arena                                   |   16.56 |   4.53x |  353.18% |         23.73 |       0.22x |     -77.93% |
| yamlcpp_arena                                    |    3.65 |   1.00x |    0.00% |        107.54 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

