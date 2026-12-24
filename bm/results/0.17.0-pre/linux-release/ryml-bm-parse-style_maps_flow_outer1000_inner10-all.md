## parse benchmark: style_maps_flow_outer1000_inner10

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-style_maps_flow_outer1000_inner10-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-style_maps_flow_outer1000_inner10-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: style_maps_flow_outer1000_inner10

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-style_maps_flow_outer1000_inner10-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-style_maps_flow_outer1000_inner10-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_maps_flow_outer1000_inner10: MB/s](./ryml-bm-parse-style_maps_flow_outer1000_inner10-all-mega_bytes_per_second.png)](./ryml-bm-parse-style_maps_flow_outer1000_inner10-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_maps_flow_outer1000_inner10: CPU time](./ryml-bm-parse-style_maps_flow_outer1000_inner10-all-cpu_time_ms.png)](./ryml-bm-parse-style_maps_flow_outer1000_inner10-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                      parse benchmark: style_maps_flow_outer1000_inner10                                     |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  108.99 |  29.31x | 2830.81% |          0.67 |       0.03x |     -96.59% |
| ryml_yaml_ievt_resize_inplace_nofilter           |   60.01 |  16.14x | 1513.79% |          1.21 |       0.06x |     -93.80% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  109.19 |  29.36x | 2836.31% |          0.67 |       0.03x |     -96.59% |
| ryml_yaml_ievt_resize_inplace_reuse              |  109.46 |  29.43x | 2843.44% |          0.67 |       0.03x |     -96.60% |
| ryml_yaml_ievt_resize_inplace_reserve            |  109.87 |  29.55x | 2854.63% |          0.66 |       0.03x |     -96.62% |
| ryml_yaml_ievt_resize_inplace                    |   60.09 |  16.16x | 1515.82% |          1.21 |       0.06x |     -93.81% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  123.51 |  33.21x | 3221.23% |          0.59 |       0.03x |     -96.99% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |   41.70 |  11.21x | 1021.29% |          1.75 |       0.09x |     -91.08% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  123.71 |  33.27x | 3226.78% |          0.59 |       0.03x |     -96.99% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  123.23 |  33.14x | 3213.84% |          0.59 |       0.03x |     -96.98% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  123.65 |  33.25x | 3224.95% |          0.59 |       0.03x |     -96.99% |
| ryml_yaml_ievt_noresize_inplace                  |   62.96 |  16.93x | 1592.95% |          1.16 |       0.06x |     -94.09% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  109.51 |  29.45x | 2844.75% |          0.67 |       0.03x |     -96.60% |
| ryml_yaml_tree_inplace_nofilter                  |   90.66 |  24.38x | 2337.82% |          0.80 |       0.04x |     -95.90% |
| ryml_yaml_tree_inplace_reuse_reserve             |  109.90 |  29.55x | 2855.32% |          0.66 |       0.03x |     -96.62% |
| ryml_yaml_tree_inplace_reuse                     |  109.49 |  29.44x | 2844.27% |          0.67 |       0.03x |     -96.60% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  109.60 |  29.47x | 2847.29% |          0.67 |       0.03x |     -96.61% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  109.41 |  29.42x | 2842.02% |          0.67 |       0.03x |     -96.60% |
| ryml_yaml_tree_inplace_reserve                   |  109.82 |  29.53x | 2853.15% |          0.66 |       0.03x |     -96.61% |
| ryml_yaml_tree_inplace                           |   90.57 |  24.36x | 2335.55% |          0.80 |       0.04x |     -95.89% |
| ryml_yaml_tree_arena_nofilter_reserve            |  108.93 |  29.29x | 2829.14% |          0.67 |       0.03x |     -96.59% |
| ryml_yaml_tree_arena_nofilter                    |   90.05 |  24.22x | 2321.59% |          0.81 |       0.04x |     -95.87% |
| ryml_yaml_tree_arena_reuse_reserve               |  109.19 |  29.36x | 2836.14% |          0.67 |       0.03x |     -96.59% |
| ryml_yaml_tree_arena_reuse                       |  109.13 |  29.35x | 2834.60% |          0.67 |       0.03x |     -96.59% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  109.00 |  29.31x | 2831.06% |          0.67 |       0.03x |     -96.59% |
| ryml_yaml_tree_arena_reuse_nofilter              |   89.72 |  24.13x | 2312.62% |          0.81 |       0.04x |     -95.86% |
| ryml_yaml_tree_arena_reserve                     |  109.19 |  29.36x | 2836.35% |          0.67 |       0.03x |     -96.59% |
| ryml_yaml_tree_arena                             |   90.03 |  24.21x | 2320.92% |          0.81 |       0.04x |     -95.87% |
| libyaml_arena                                    |   25.86 |   6.95x |  595.46% |          2.82 |       0.14x |     -85.62% |
| libyaml_arena_reuse                              |   27.41 |   7.37x |  636.98% |          2.66 |       0.14x |     -86.43% |
| libfyaml_arena                                   |   10.43 |   2.80x |  180.42% |          6.99 |       0.36x |     -64.34% |
| yamlcpp_arena                                    |    3.72 |   1.00x |    0.00% |         19.60 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

