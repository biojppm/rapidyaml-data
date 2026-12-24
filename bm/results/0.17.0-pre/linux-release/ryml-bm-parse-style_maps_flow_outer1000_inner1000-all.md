## parse benchmark: style_maps_flow_outer1000_inner1000

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-style_maps_flow_outer1000_inner1000-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-style_maps_flow_outer1000_inner1000-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: style_maps_flow_outer1000_inner1000

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-style_maps_flow_outer1000_inner1000-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-style_maps_flow_outer1000_inner1000-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_maps_flow_outer1000_inner1000: MB/s](./ryml-bm-parse-style_maps_flow_outer1000_inner1000-all-mega_bytes_per_second.png)](./ryml-bm-parse-style_maps_flow_outer1000_inner1000-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_maps_flow_outer1000_inner1000: CPU time](./ryml-bm-parse-style_maps_flow_outer1000_inner1000-all-cpu_time_ms.png)](./ryml-bm-parse-style_maps_flow_outer1000_inner1000-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                     parse benchmark: style_maps_flow_outer1000_inner1000                                    |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  127.42 |  33.56x | 3255.98% |         68.94 |       0.03x |     -97.02% |
| ryml_yaml_ievt_resize_inplace_nofilter           |   67.02 |  17.65x | 1665.01% |        131.07 |       0.06x |     -94.33% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  116.35 |  30.64x | 2964.33% |         75.50 |       0.03x |     -96.74% |
| ryml_yaml_ievt_resize_inplace_reuse              |  113.12 |  29.79x | 2879.31% |         77.65 |       0.03x |     -96.64% |
| ryml_yaml_ievt_resize_inplace_reserve            |  113.29 |  29.84x | 2883.79% |         77.53 |       0.03x |     -96.65% |
| ryml_yaml_ievt_resize_inplace                    |   59.07 |  15.56x | 1455.82% |        148.70 |       0.06x |     -93.57% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  151.06 |  39.79x | 3878.54% |         58.15 |       0.03x |     -97.49% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |   53.53 |  14.10x | 1309.96% |        164.08 |       0.07x |     -92.91% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  151.25 |  39.84x | 3883.54% |         58.08 |       0.03x |     -97.49% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  150.97 |  39.76x | 3876.11% |         58.18 |       0.03x |     -97.48% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  147.10 |  38.74x | 3774.34% |         59.71 |       0.03x |     -97.42% |
| ryml_yaml_ievt_noresize_inplace                  |   76.51 |  20.15x | 1915.17% |        114.80 |       0.05x |     -95.04% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  119.34 |  31.43x | 3043.09% |         73.61 |       0.03x |     -96.82% |
| ryml_yaml_tree_inplace_nofilter                  |   87.06 |  22.93x | 2192.92% |        100.90 |       0.04x |     -95.64% |
| ryml_yaml_tree_inplace_reuse_reserve             |  134.52 |  35.43x | 3442.98% |         65.30 |       0.03x |     -97.18% |
| ryml_yaml_tree_inplace_reuse                     |  133.95 |  35.28x | 3428.00% |         65.57 |       0.03x |     -97.17% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  132.51 |  34.90x | 3390.03% |         66.29 |       0.03x |     -97.13% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  133.56 |  35.18x | 3417.56% |         65.77 |       0.03x |     -97.16% |
| ryml_yaml_tree_inplace_reserve                   |  122.09 |  32.16x | 3115.66% |         71.94 |       0.03x |     -96.89% |
| ryml_yaml_tree_inplace                           |   93.40 |  24.60x | 2359.89% |         94.05 |       0.04x |     -95.93% |
| ryml_yaml_tree_arena_nofilter_reserve            |  120.19 |  31.65x | 3065.50% |         73.08 |       0.03x |     -96.84% |
| ryml_yaml_tree_arena_nofilter                    |   91.72 |  24.16x | 2315.70% |         95.77 |       0.04x |     -95.86% |
| ryml_yaml_tree_arena_reuse_reserve               |  131.64 |  34.67x | 3367.15% |         66.73 |       0.03x |     -97.12% |
| ryml_yaml_tree_arena_reuse                       |  132.40 |  34.87x | 3387.13% |         66.34 |       0.03x |     -97.13% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  131.93 |  34.75x | 3374.68% |         66.58 |       0.03x |     -97.12% |
| ryml_yaml_tree_arena_reuse_nofilter              |   92.81 |  24.44x | 2344.40% |         94.64 |       0.04x |     -95.91% |
| ryml_yaml_tree_arena_reserve                     |  120.37 |  31.70x | 3070.17% |         72.98 |       0.03x |     -96.85% |
| ryml_yaml_tree_arena                             |   92.73 |  24.42x | 2342.15% |         94.73 |       0.04x |     -95.91% |
| libyaml_arena                                    |   26.21 |   6.90x |  590.29% |        335.14 |       0.14x |     -85.51% |
| libyaml_arena_reuse                              |   33.99 |   8.95x |  795.10% |        258.46 |       0.11x |     -88.83% |
| libfyaml_arena                                   |    0.61 |   0.16x |  -83.96% |      14425.50 |       6.24x |     523.54% |
| yamlcpp_arena                                    |    3.80 |   1.00x |    0.00% |       2313.47 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

