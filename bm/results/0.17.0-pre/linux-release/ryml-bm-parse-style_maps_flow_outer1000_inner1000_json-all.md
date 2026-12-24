## parse benchmark: style_maps_flow_outer1000_inner1000_json

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-style_maps_flow_outer1000_inner1000_json-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-style_maps_flow_outer1000_inner1000_json-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: style_maps_flow_outer1000_inner1000_json

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-style_maps_flow_outer1000_inner1000_json-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-style_maps_flow_outer1000_inner1000_json-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_maps_flow_outer1000_inner1000_json: MB/s](./ryml-bm-parse-style_maps_flow_outer1000_inner1000_json-all-mega_bytes_per_second.png)](./ryml-bm-parse-style_maps_flow_outer1000_inner1000_json-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_maps_flow_outer1000_inner1000_json: CPU time](./ryml-bm-parse-style_maps_flow_outer1000_inner1000_json-all-cpu_time_ms.png)](./ryml-bm-parse-style_maps_flow_outer1000_inner1000_json-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                  parse benchmark: style_maps_flow_outer1000_inner1000_json                                  |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  126.36 |  34.51x | 3351.33% |         69.52 |       0.03x |     -97.10% |
| ryml_yaml_ievt_resize_inplace_nofilter           |   66.29 |  18.11x | 1710.72% |        132.50 |       0.06x |     -94.48% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  123.68 |  33.78x | 3278.29% |         71.02 |       0.03x |     -97.04% |
| ryml_yaml_ievt_resize_inplace_reuse              |  113.00 |  30.86x | 2986.50% |         77.74 |       0.03x |     -96.76% |
| ryml_yaml_ievt_resize_inplace_reserve            |  113.37 |  30.97x | 2996.65% |         77.48 |       0.03x |     -96.77% |
| ryml_yaml_ievt_resize_inplace                    |   59.51 |  16.26x | 1525.53% |        147.60 |       0.06x |     -93.85% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  150.81 |  41.19x | 4019.21% |         58.25 |       0.02x |     -97.57% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |   53.65 |  14.66x | 1365.51% |        163.72 |       0.07x |     -93.18% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  150.80 |  41.19x | 4019.01% |         58.25 |       0.02x |     -97.57% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  150.82 |  41.20x | 4019.67% |         58.24 |       0.02x |     -97.57% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  147.81 |  40.37x | 3937.32% |         59.43 |       0.02x |     -97.52% |
| ryml_yaml_ievt_noresize_inplace                  |   76.61 |  20.93x | 1992.61% |        114.66 |       0.05x |     -95.22% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  122.84 |  33.55x | 3255.32% |         71.51 |       0.03x |     -97.02% |
| ryml_yaml_tree_inplace_nofilter                  |   88.90 |  24.28x | 2328.13% |         98.81 |       0.04x |     -95.88% |
| ryml_yaml_tree_inplace_reuse_reserve             |  134.02 |  36.61x | 3560.75% |         65.54 |       0.03x |     -97.27% |
| ryml_yaml_tree_inplace_reuse                     |  134.07 |  36.62x | 3562.13% |         65.52 |       0.03x |     -97.27% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  133.85 |  36.56x | 3556.12% |         65.62 |       0.03x |     -97.26% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  133.98 |  36.60x | 3559.72% |         65.56 |       0.03x |     -97.27% |
| ryml_yaml_tree_inplace_reserve                   |  123.22 |  33.66x | 3265.68% |         71.29 |       0.03x |     -97.03% |
| ryml_yaml_tree_inplace                           |   88.90 |  24.28x | 2328.24% |         98.81 |       0.04x |     -95.88% |
| ryml_yaml_tree_arena_nofilter_reserve            |  121.31 |  33.14x | 3213.64% |         72.41 |       0.03x |     -96.98% |
| ryml_yaml_tree_arena_nofilter                    |   87.86 |  24.00x | 2299.86% |         99.98 |       0.04x |     -95.83% |
| ryml_yaml_tree_arena_reuse_reserve               |  132.88 |  36.30x | 3529.51% |         66.11 |       0.03x |     -97.24% |
| ryml_yaml_tree_arena_reuse                       |  132.53 |  36.20x | 3520.04% |         66.28 |       0.03x |     -97.24% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  132.20 |  36.11x | 3510.83% |         66.45 |       0.03x |     -97.23% |
| ryml_yaml_tree_arena_reuse_nofilter              |   87.90 |  24.01x | 2301.01% |         99.93 |       0.04x |     -95.84% |
| ryml_yaml_tree_arena_reserve                     |  121.27 |  33.12x | 3212.38% |         72.43 |       0.03x |     -96.98% |
| ryml_yaml_tree_arena                             |   88.08 |  24.06x | 2305.92% |         99.72 |       0.04x |     -95.84% |
| libyaml_arena                                    |   24.95 |   6.82x |  581.51% |        352.05 |       0.15x |     -85.33% |
| libyaml_arena_reuse                              |   33.00 |   9.01x |  801.31% |        266.20 |       0.11x |     -88.91% |
| libfyaml_arena                                   |    0.61 |   0.17x |  -83.38% |      14433.41 |       6.02x |     501.57% |
| yamlcpp_arena                                    |    3.66 |   1.00x |    0.00% |       2399.30 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

