## parse benchmark: style_maps_flow_outer1000_inner10_json

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-style_maps_flow_outer1000_inner10_json-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-style_maps_flow_outer1000_inner10_json-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: style_maps_flow_outer1000_inner10_json

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-style_maps_flow_outer1000_inner10_json-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-style_maps_flow_outer1000_inner10_json-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_maps_flow_outer1000_inner10_json: MB/s](./ryml-bm-parse-style_maps_flow_outer1000_inner10_json-all-mega_bytes_per_second.png)](./ryml-bm-parse-style_maps_flow_outer1000_inner10_json-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_maps_flow_outer1000_inner10_json: CPU time](./ryml-bm-parse-style_maps_flow_outer1000_inner10_json-all-cpu_time_ms.png)](./ryml-bm-parse-style_maps_flow_outer1000_inner10_json-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                   parse benchmark: style_maps_flow_outer1000_inner10_json                                   |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  109.86 |  30.33x | 2933.17% |          0.66 |       0.03x |     -96.70% |
| ryml_yaml_ievt_resize_inplace_nofilter           |   60.35 |  16.66x | 1566.33% |          1.21 |       0.06x |     -94.00% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  110.50 |  30.51x | 2950.92% |          0.66 |       0.03x |     -96.72% |
| ryml_yaml_ievt_resize_inplace_reuse              |  109.88 |  30.34x | 2933.82% |          0.66 |       0.03x |     -96.70% |
| ryml_yaml_ievt_resize_inplace_reserve            |  110.51 |  30.51x | 2951.25% |          0.66 |       0.03x |     -96.72% |
| ryml_yaml_ievt_resize_inplace                    |   60.42 |  16.68x | 1568.26% |          1.21 |       0.06x |     -94.01% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  124.56 |  34.39x | 3338.98% |          0.59 |       0.03x |     -97.09% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |   42.28 |  11.67x | 1067.37% |          1.72 |       0.09x |     -91.43% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  124.97 |  34.50x | 3350.45% |          0.58 |       0.03x |     -97.10% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  124.70 |  34.43x | 3343.05% |          0.58 |       0.03x |     -97.10% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  124.88 |  34.48x | 3347.90% |          0.58 |       0.03x |     -97.10% |
| ryml_yaml_ievt_noresize_inplace                  |   63.58 |  17.55x | 1655.43% |          1.15 |       0.06x |     -94.30% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  110.42 |  30.49x | 2948.64% |          0.66 |       0.03x |     -96.72% |
| ryml_yaml_tree_inplace_nofilter                  |   91.14 |  25.16x | 2416.29% |          0.80 |       0.04x |     -96.03% |
| ryml_yaml_tree_inplace_reuse_reserve             |  110.10 |  30.40x | 2939.99% |          0.66 |       0.03x |     -96.71% |
| ryml_yaml_tree_inplace_reuse                     |  110.38 |  30.48x | 2947.57% |          0.66 |       0.03x |     -96.72% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  110.04 |  30.38x | 2938.18% |          0.66 |       0.03x |     -96.71% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  109.77 |  30.31x | 2930.70% |          0.66 |       0.03x |     -96.70% |
| ryml_yaml_tree_inplace_reserve                   |  110.20 |  30.43x | 2942.69% |          0.66 |       0.03x |     -96.71% |
| ryml_yaml_tree_inplace                           |   90.89 |  25.09x | 2409.38% |          0.80 |       0.04x |     -96.01% |
| ryml_yaml_tree_arena_nofilter_reserve            |  109.73 |  30.30x | 2929.70% |          0.66 |       0.03x |     -96.70% |
| ryml_yaml_tree_arena_nofilter                    |   90.88 |  25.09x | 2409.07% |          0.80 |       0.04x |     -96.01% |
| ryml_yaml_tree_arena_reuse_reserve               |  109.63 |  30.27x | 2926.76% |          0.67 |       0.03x |     -96.70% |
| ryml_yaml_tree_arena_reuse                       |  109.79 |  30.31x | 2931.44% |          0.66 |       0.03x |     -96.70% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  109.43 |  30.21x | 2921.37% |          0.67 |       0.03x |     -96.69% |
| ryml_yaml_tree_arena_reuse_nofilter              |   90.36 |  24.95x | 2394.96% |          0.81 |       0.04x |     -95.99% |
| ryml_yaml_tree_arena_reserve                     |  109.53 |  30.24x | 2924.07% |          0.67 |       0.03x |     -96.69% |
| ryml_yaml_tree_arena                             |   90.65 |  25.03x | 2402.85% |          0.80 |       0.04x |     -96.00% |
| libyaml_arena                                    |   25.07 |   6.92x |  592.17% |          2.91 |       0.14x |     -85.55% |
| libyaml_arena_reuse                              |   26.20 |   7.23x |  623.42% |          2.78 |       0.14x |     -86.18% |
| libfyaml_arena                                   |   10.50 |   2.90x |  189.88% |          6.94 |       0.34x |     -65.50% |
| yamlcpp_arena                                    |    3.62 |   1.00x |    0.00% |         20.13 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

