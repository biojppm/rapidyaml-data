## parse benchmark: style_seqs_flow_outer1000_inner1000_json

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-style_seqs_flow_outer1000_inner1000_json-ryml_tree_estimate'>ryml_tree_estimate</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-style_seqs_flow_outer1000_inner1000_json-ryml_tree_estimate"/>

### parse benchmark: style_seqs_flow_outer1000_inner1000_json

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-style_seqs_flow_outer1000_inner1000_json-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-style_seqs_flow_outer1000_inner1000_json-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_seqs_flow_outer1000_inner1000_json: MB/s](./ryml-bm-parse-style_seqs_flow_outer1000_inner1000_json-all-mega_bytes_per_second.png)](./ryml-bm-parse-style_seqs_flow_outer1000_inner1000_json-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_seqs_flow_outer1000_inner1000_json: CPU time](./ryml-bm-parse-style_seqs_flow_outer1000_inner1000_json-all-cpu_time_ms.png)](./ryml-bm-parse-style_seqs_flow_outer1000_inner1000_json-all-cpu_time_ms.png)

```
+--------------------------------------------------------------------------------------------------------------------------------+
|                                   parse benchmark: style_seqs_flow_outer1000_inner1000_json                                    |
+--------------------------------------------------+---------+----------+------------+---------------+-------------+-------------+
| function                                         |    MB/s |  MB/s(x) |    MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+----------+------------+---------------+-------------+-------------+
| ryml_tree_estimate                               | 5679.08 | 1791.33x | 179032.98% |          0.69 |       0.00x |     -99.94% |
| ryml_ievt_estimate                               |  745.75 |  235.23x |  23422.95% |          5.22 |       0.00x |     -99.57% |
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  141.49 |   44.63x |   4362.94% |         27.52 |       0.02x |     -97.76% |
| ryml_yaml_ievt_resize_inplace_nofilter           |   76.60 |   24.16x |   2316.22% |         50.83 |       0.04x |     -95.86% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  134.36 |   42.38x |   4138.15% |         28.98 |       0.02x |     -97.64% |
| ryml_yaml_ievt_resize_inplace_reuse              |  134.64 |   42.47x |   4146.99% |         28.92 |       0.02x |     -97.65% |
| ryml_yaml_ievt_resize_inplace_reserve            |  131.40 |   41.45x |   4044.61% |         29.64 |       0.02x |     -97.59% |
| ryml_yaml_ievt_resize_inplace                    |   77.22 |   24.36x |   2335.68% |         50.43 |       0.04x |     -95.89% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  154.49 |   48.73x |   4773.04% |         25.21 |       0.02x |     -97.95% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |   53.06 |   16.74x |   1573.52% |         73.39 |       0.06x |     -94.02% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  153.98 |   48.57x |   4756.98% |         25.29 |       0.02x |     -97.94% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  153.42 |   48.39x |   4739.12% |         25.38 |       0.02x |     -97.93% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  154.24 |   48.65x |   4765.12% |         25.25 |       0.02x |     -97.94% |
| ryml_yaml_ievt_noresize_inplace                  |   79.06 |   24.94x |   2393.76% |         49.25 |       0.04x |     -95.99% |
| ryml_yaml_tree_inplace_nofilter_reserve          |   90.88 |   28.67x |   2766.64% |         42.85 |       0.03x |     -96.51% |
| ryml_yaml_tree_inplace_nofilter                  |   57.72 |   18.21x |   1720.72% |         67.46 |       0.05x |     -94.51% |
| ryml_yaml_tree_inplace_reuse_reserve             |  109.51 |   34.54x |   3354.25% |         35.56 |       0.03x |     -97.11% |
| ryml_yaml_tree_inplace_reuse                     |  110.16 |   34.75x |   3374.68% |         35.35 |       0.03x |     -97.12% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  110.45 |   34.84x |   3383.97% |         35.25 |       0.03x |     -97.13% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  110.47 |   34.85x |   3384.53% |         35.25 |       0.03x |     -97.13% |
| ryml_yaml_tree_inplace_reserve                   |   90.01 |   28.39x |   2739.08% |         43.26 |       0.04x |     -96.48% |
| ryml_yaml_tree_inplace                           |   58.90 |   18.58x |   1757.79% |         66.11 |       0.05x |     -94.62% |
| ryml_yaml_tree_arena_nofilter_reserve            |   88.40 |   27.88x |   2688.45% |         44.05 |       0.04x |     -96.41% |
| ryml_yaml_tree_arena_nofilter                    |   58.99 |   18.61x |   1760.74% |         66.01 |       0.05x |     -94.63% |
| ryml_yaml_tree_arena_reuse_reserve               |  109.02 |   34.39x |   3338.81% |         35.72 |       0.03x |     -97.09% |
| ryml_yaml_tree_arena_reuse                       |  109.00 |   34.38x |   3338.25% |         35.72 |       0.03x |     -97.09% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  109.26 |   34.46x |   3346.27% |         35.64 |       0.03x |     -97.10% |
| ryml_yaml_tree_arena_reuse_nofilter              |   58.94 |   18.59x |   1759.07% |         66.07 |       0.05x |     -94.62% |
| ryml_yaml_tree_arena_reserve                     |   88.45 |   27.90x |   2689.86% |         44.03 |       0.04x |     -96.42% |
| ryml_yaml_tree_arena                             |   58.83 |   18.56x |   1755.65% |         66.19 |       0.05x |     -94.61% |
| ryml_json_ievt_resize_inplace_nofilter_reserve   |  162.17 |   51.15x |   5015.20% |         24.01 |       0.02x |     -98.05% |
| ryml_json_ievt_resize_inplace_nofilter           |  113.85 |   35.91x |   3490.98% |         34.20 |       0.03x |     -97.22% |
| ryml_json_ievt_resize_inplace_reuse_nofilter     |  192.42 |   60.70x |   5969.55% |         20.24 |       0.02x |     -98.35% |
| ryml_json_ievt_resize_inplace_reuse              |  192.80 |   60.82x |   5981.57% |         20.20 |       0.02x |     -98.36% |
| ryml_json_ievt_resize_inplace_reserve            |  171.20 |   54.00x |   5300.21% |         22.74 |       0.02x |     -98.15% |
| ryml_json_ievt_resize_inplace                    |  113.72 |   35.87x |   3486.89% |         34.24 |       0.03x |     -97.21% |
| ryml_json_ievt_noresize_inplace_nofilter_reserve |  231.71 |   73.09x |   7208.80% |         16.81 |       0.01x |     -98.63% |
| ryml_json_ievt_noresize_inplace_nofilter         |  119.30 |   37.63x |   3663.09% |         32.64 |       0.03x |     -97.34% |
| ryml_json_ievt_noresize_inplace_reuse_nofilter   |  231.13 |   72.90x |   7190.49% |         16.85 |       0.01x |     -98.63% |
| ryml_json_ievt_noresize_inplace_reuse            |  230.13 |   72.59x |   7158.97% |         16.92 |       0.01x |     -98.62% |
| ryml_json_ievt_noresize_inplace_reserve          |  231.13 |   72.91x |   7190.51% |         16.85 |       0.01x |     -98.63% |
| ryml_json_ievt_noresize_inplace                  |  119.66 |   37.75x |   3674.54% |         32.54 |       0.03x |     -97.35% |
| ryml_json_tree_inplace_nofilter_reserve          |  103.30 |   32.58x |   3158.31% |         37.70 |       0.03x |     -96.93% |
| ryml_json_tree_inplace_nofilter                  |   63.44 |   20.01x |   1901.16% |         61.38 |       0.05x |     -95.00% |
| ryml_json_tree_inplace_reuse_reserve             |  145.23 |   45.81x |   4480.90% |         26.81 |       0.02x |     -97.82% |
| ryml_json_tree_inplace_reuse                     |  145.16 |   45.79x |   4478.78% |         26.83 |       0.02x |     -97.82% |
| ryml_json_tree_inplace_reuse_nofilter_reserve    |  144.28 |   45.51x |   4451.01% |         26.99 |       0.02x |     -97.80% |
| ryml_json_tree_inplace_reuse_nofilter            |  145.16 |   45.79x |   4478.60% |         26.83 |       0.02x |     -97.82% |
| ryml_json_tree_inplace_reserve                   |  103.74 |   32.72x |   3172.36% |         37.53 |       0.03x |     -96.94% |
| ryml_json_tree_inplace                           |   63.57 |   20.05x |   1905.09% |         61.26 |       0.05x |     -95.01% |
| ryml_json_tree_arena_nofilter_reserve            |  102.02 |   32.18x |   3117.87% |         38.17 |       0.03x |     -96.89% |
| ryml_json_tree_arena_nofilter                    |   62.92 |   19.85x |   1884.71% |         61.89 |       0.05x |     -94.96% |
| ryml_json_tree_arena_reuse_reserve               |  143.25 |   45.19x |   4418.59% |         27.18 |       0.02x |     -97.79% |
| ryml_json_tree_arena_reuse                       |  143.26 |   45.19x |   4418.76% |         27.18 |       0.02x |     -97.79% |
| ryml_json_tree_arena_reuse_nofilter_reserve      |  142.55 |   44.96x |   4396.39% |         27.32 |       0.02x |     -97.78% |
| ryml_json_tree_arena_reuse_nofilter              |  142.84 |   45.06x |   4405.60% |         27.26 |       0.02x |     -97.78% |
| ryml_json_tree_arena_reserve                     |  102.23 |   32.25x |   3124.52% |         38.09 |       0.03x |     -96.90% |
| ryml_json_tree_arena                             |   62.92 |   19.85x |   1884.51% |         61.89 |       0.05x |     -94.96% |
| libyaml_arena                                    |   17.00 |    5.36x |    436.22% |        229.06 |       0.19x |     -81.35% |
| libyaml_arena_reuse                              |   29.23 |    9.22x |    821.97% |        133.22 |       0.11x |     -89.15% |
| libfyaml_arena                                   |   14.72 |    4.64x |    364.31% |        264.54 |       0.22x |     -78.46% |
| yamlcpp_arena                                    |    3.17 |    1.00x |      0.00% |       1228.27 |       1.00x |       0.00% |
| rapidjson_arena                                  |  387.38 |  122.19x |  12118.92% |         10.05 |       0.01x |     -99.18% |
| rapidjson_inplace                                |  406.63 |  128.26x |  12726.20% |          9.58 |       0.01x |     -99.22% |
| sajson_arena                                     |  212.91 |   67.16x |   6615.70% |         18.29 |       0.01x |     -98.51% |
| sajson_inplace                                   |  217.87 |   68.72x |   6772.22% |         17.87 |       0.01x |     -98.54% |
| jsoncpp_arena                                    |   26.09 |    8.23x |    722.83% |        149.27 |       0.12x |     -87.85% |
| nlohmann_arena                                   |   72.53 |   22.88x |   2187.65% |         53.69 |       0.04x |     -95.63% |
+--------------------------------------------------+---------+----------+------------+---------------+-------------+-------------+
```

