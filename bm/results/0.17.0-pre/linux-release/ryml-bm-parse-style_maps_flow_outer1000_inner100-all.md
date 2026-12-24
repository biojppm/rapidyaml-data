## parse benchmark: style_maps_flow_outer1000_inner100

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-style_maps_flow_outer1000_inner100-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-style_maps_flow_outer1000_inner100-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: style_maps_flow_outer1000_inner100

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-style_maps_flow_outer1000_inner100-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-style_maps_flow_outer1000_inner100-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_maps_flow_outer1000_inner100: MB/s](./ryml-bm-parse-style_maps_flow_outer1000_inner100-all-mega_bytes_per_second.png)](./ryml-bm-parse-style_maps_flow_outer1000_inner100-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_maps_flow_outer1000_inner100: CPU time](./ryml-bm-parse-style_maps_flow_outer1000_inner100-all-cpu_time_ms.png)](./ryml-bm-parse-style_maps_flow_outer1000_inner100-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                     parse benchmark: style_maps_flow_outer1000_inner100                                     |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  124.24 |  33.76x | 3276.04% |          6.30 |       0.03x |     -97.04% |
| ryml_yaml_ievt_resize_inplace_nofilter           |   64.74 |  17.59x | 1659.11% |         12.10 |       0.06x |     -94.32% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  117.34 |  31.89x | 3088.58% |          6.67 |       0.03x |     -96.86% |
| ryml_yaml_ievt_resize_inplace_reuse              |  120.09 |  32.63x | 3163.15% |          6.52 |       0.03x |     -96.94% |
| ryml_yaml_ievt_resize_inplace_reserve            |  119.07 |  32.36x | 3135.55% |          6.58 |       0.03x |     -96.91% |
| ryml_yaml_ievt_resize_inplace                    |   65.29 |  17.74x | 1674.01% |         11.99 |       0.06x |     -94.36% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  137.73 |  37.43x | 3642.68% |          5.68 |       0.03x |     -97.33% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |   46.77 |  12.71x | 1170.91% |         16.74 |       0.08x |     -92.13% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  137.95 |  37.49x | 3648.65% |          5.68 |       0.03x |     -97.33% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  137.90 |  37.47x | 3647.24% |          5.68 |       0.03x |     -97.33% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  138.14 |  37.54x | 3653.66% |          5.67 |       0.03x |     -97.34% |
| ryml_yaml_ievt_noresize_inplace                  |   70.23 |  19.08x | 1808.24% |         11.15 |       0.05x |     -94.76% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  123.63 |  33.59x | 3259.40% |          6.33 |       0.03x |     -97.02% |
| ryml_yaml_tree_inplace_nofilter                  |  123.70 |  33.61x | 3261.27% |          6.33 |       0.03x |     -97.02% |
| ryml_yaml_tree_inplace_reuse_reserve             |  123.57 |  33.58x | 3257.77% |          6.34 |       0.03x |     -97.02% |
| ryml_yaml_tree_inplace_reuse                     |  123.79 |  33.64x | 3263.67% |          6.33 |       0.03x |     -97.03% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  122.93 |  33.40x | 3240.32% |          6.37 |       0.03x |     -97.01% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  122.78 |  33.36x | 3236.35% |          6.38 |       0.03x |     -97.00% |
| ryml_yaml_tree_inplace_reserve                   |  123.64 |  33.60x | 3259.59% |          6.33 |       0.03x |     -97.02% |
| ryml_yaml_tree_inplace                           |  123.48 |  33.55x | 3255.45% |          6.34 |       0.03x |     -97.02% |
| ryml_yaml_tree_arena_nofilter_reserve            |  122.23 |  33.21x | 3221.39% |          6.41 |       0.03x |     -96.99% |
| ryml_yaml_tree_arena_nofilter                    |  122.68 |  33.34x | 3233.71% |          6.38 |       0.03x |     -97.00% |
| ryml_yaml_tree_arena_reuse_reserve               |  122.55 |  33.30x | 3230.00% |          6.39 |       0.03x |     -97.00% |
| ryml_yaml_tree_arena_reuse                       |  122.70 |  33.34x | 3234.20% |          6.38 |       0.03x |     -97.00% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  121.75 |  33.08x | 3208.46% |          6.43 |       0.03x |     -96.98% |
| ryml_yaml_tree_arena_reuse_nofilter              |  121.27 |  32.95x | 3195.18% |          6.46 |       0.03x |     -96.97% |
| ryml_yaml_tree_arena_reserve                     |  122.48 |  33.28x | 3228.12% |          6.39 |       0.03x |     -97.00% |
| ryml_yaml_tree_arena                             |  122.28 |  33.23x | 3222.68% |          6.40 |       0.03x |     -96.99% |
| libyaml_arena                                    |   25.28 |   6.87x |  586.89% |         30.98 |       0.15x |     -85.44% |
| libyaml_arena_reuse                              |   26.84 |   7.29x |  629.32% |         29.17 |       0.14x |     -86.29% |
| libfyaml_arena                                   |    4.01 |   1.09x |    8.97% |        195.26 |       0.92x |      -8.23% |
| yamlcpp_arena                                    |    3.68 |   1.00x |    0.00% |        212.77 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

