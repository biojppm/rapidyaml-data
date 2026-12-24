## parse benchmark: style_seqs_flow_outer1000_inner100_json

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-style_seqs_flow_outer1000_inner100_json-ryml_tree_estimate'>ryml_tree_estimate</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-style_seqs_flow_outer1000_inner100_json-ryml_tree_estimate"/>

### parse benchmark: style_seqs_flow_outer1000_inner100_json

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-style_seqs_flow_outer1000_inner100_json-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-style_seqs_flow_outer1000_inner100_json-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_seqs_flow_outer1000_inner100_json: MB/s](./ryml-bm-parse-style_seqs_flow_outer1000_inner100_json-all-mega_bytes_per_second.png)](./ryml-bm-parse-style_seqs_flow_outer1000_inner100_json-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_seqs_flow_outer1000_inner100_json: CPU time](./ryml-bm-parse-style_seqs_flow_outer1000_inner100_json-all-cpu_time_ms.png)](./ryml-bm-parse-style_seqs_flow_outer1000_inner100_json-all-cpu_time_ms.png)

```
+--------------------------------------------------------------------------------------------------------------------------------+
|                                    parse benchmark: style_seqs_flow_outer1000_inner100_json                                    |
+--------------------------------------------------+---------+----------+------------+---------------+-------------+-------------+
| function                                         |    MB/s |  MB/s(x) |    MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+----------+------------+---------------+-------------+-------------+
| ryml_tree_estimate                               | 5397.20 | 1512.17x | 151117.40% |          0.07 |       0.00x |     -99.93% |
| ryml_ievt_estimate                               |  737.69 |  206.68x |  20568.31% |          0.53 |       0.00x |     -99.52% |
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  141.90 |   39.76x |   3875.68% |          2.77 |       0.03x |     -97.48% |
| ryml_yaml_ievt_resize_inplace_nofilter           |   74.36 |   20.83x |   1983.46% |          5.28 |       0.05x |     -95.20% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  141.86 |   39.75x |   3874.63% |          2.77 |       0.03x |     -97.48% |
| ryml_yaml_ievt_resize_inplace_reuse              |  137.47 |   38.52x |   3751.74% |          2.86 |       0.03x |     -97.40% |
| ryml_yaml_ievt_resize_inplace_reserve            |  133.28 |   37.34x |   3634.23% |          2.95 |       0.03x |     -97.32% |
| ryml_yaml_ievt_resize_inplace                    |   74.30 |   20.82x |   1981.82% |          5.29 |       0.05x |     -95.20% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  153.02 |   42.87x |   4187.41% |          2.57 |       0.02x |     -97.67% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |   52.04 |   14.58x |   1358.13% |          7.55 |       0.07x |     -93.14% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  153.17 |   42.91x |   4191.36% |          2.57 |       0.02x |     -97.67% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  152.81 |   42.81x |   4181.31% |          2.57 |       0.02x |     -97.66% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  153.19 |   42.92x |   4192.08% |          2.57 |       0.02x |     -97.67% |
| ryml_yaml_ievt_noresize_inplace                  |   78.33 |   21.95x |   2094.69% |          5.02 |       0.05x |     -95.44% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  121.59 |   34.07x |   3306.67% |          3.23 |       0.03x |     -97.06% |
| ryml_yaml_tree_inplace_nofilter                  |  121.50 |   34.04x |   3304.17% |          3.23 |       0.03x |     -97.06% |
| ryml_yaml_tree_inplace_reuse_reserve             |  121.46 |   34.03x |   3303.06% |          3.24 |       0.03x |     -97.06% |
| ryml_yaml_tree_inplace_reuse                     |  121.37 |   34.01x |   3300.65% |          3.24 |       0.03x |     -97.06% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  119.77 |   33.56x |   3255.72% |          3.28 |       0.03x |     -97.02% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  120.89 |   33.87x |   3286.95% |          3.25 |       0.03x |     -97.05% |
| ryml_yaml_tree_inplace_reserve                   |  121.12 |   33.93x |   3293.49% |          3.24 |       0.03x |     -97.05% |
| ryml_yaml_tree_inplace                           |  121.18 |   33.95x |   3295.16% |          3.24 |       0.03x |     -97.05% |
| ryml_yaml_tree_arena_nofilter_reserve            |  119.24 |   33.41x |   3240.77% |          3.30 |       0.03x |     -97.01% |
| ryml_yaml_tree_arena_nofilter                    |  119.99 |   33.62x |   3261.81% |          3.28 |       0.03x |     -97.03% |
| ryml_yaml_tree_arena_reuse_reserve               |  120.16 |   33.67x |   3266.59% |          3.27 |       0.03x |     -97.03% |
| ryml_yaml_tree_arena_reuse                       |  120.38 |   33.73x |   3272.86% |          3.26 |       0.03x |     -97.04% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  119.62 |   33.52x |   3251.56% |          3.29 |       0.03x |     -97.02% |
| ryml_yaml_tree_arena_reuse_nofilter              |  119.05 |   33.35x |   3235.40% |          3.30 |       0.03x |     -97.00% |
| ryml_yaml_tree_arena_reserve                     |  120.14 |   33.66x |   3266.05% |          3.27 |       0.03x |     -97.03% |
| ryml_yaml_tree_arena                             |  120.48 |   33.75x |   3275.46% |          3.26 |       0.03x |     -97.04% |
| ryml_json_ievt_resize_inplace_nofilter_reserve   |  159.11 |   44.58x |   4357.79% |          2.47 |       0.02x |     -97.76% |
| ryml_json_ievt_resize_inplace_nofilter           |  110.89 |   31.07x |   3006.75% |          3.54 |       0.03x |     -96.78% |
| ryml_json_ievt_resize_inplace_reuse_nofilter     |  193.09 |   54.10x |   5309.96% |          2.04 |       0.02x |     -98.15% |
| ryml_json_ievt_resize_inplace_reuse              |  193.72 |   54.28x |   5327.65% |          2.03 |       0.02x |     -98.16% |
| ryml_json_ievt_resize_inplace_reserve            |  163.13 |   45.70x |   4470.48% |          2.41 |       0.02x |     -97.81% |
| ryml_json_ievt_resize_inplace                    |  108.17 |   30.31x |   2930.68% |          3.63 |       0.03x |     -96.70% |
| ryml_json_ievt_noresize_inplace_nofilter_reserve |  227.73 |   63.81x |   6280.61% |          1.73 |       0.02x |     -98.43% |
| ryml_json_ievt_noresize_inplace_nofilter         |  118.35 |   33.16x |   3215.95% |          3.32 |       0.03x |     -96.98% |
| ryml_json_ievt_noresize_inplace_reuse_nofilter   |  228.37 |   63.98x |   6298.34% |          1.72 |       0.02x |     -98.44% |
| ryml_json_ievt_noresize_inplace_reuse            |  228.29 |   63.96x |   6296.26% |          1.72 |       0.02x |     -98.44% |
| ryml_json_ievt_noresize_inplace_reserve          |  227.79 |   63.82x |   6282.14% |          1.73 |       0.02x |     -98.43% |
| ryml_json_ievt_noresize_inplace                  |  118.24 |   33.13x |   3212.95% |          3.32 |       0.03x |     -96.98% |
| ryml_json_tree_inplace_nofilter_reserve          |  176.41 |   49.43x |   4842.73% |          2.23 |       0.02x |     -97.98% |
| ryml_json_tree_inplace_nofilter                  |  176.30 |   49.39x |   4839.41% |          2.23 |       0.02x |     -97.98% |
| ryml_json_tree_inplace_reuse_reserve             |  175.91 |   49.29x |   4828.67% |          2.23 |       0.02x |     -97.97% |
| ryml_json_tree_inplace_reuse                     |  175.72 |   49.23x |   4823.28% |          2.24 |       0.02x |     -97.97% |
| ryml_json_tree_inplace_reuse_nofilter_reserve    |  174.79 |   48.97x |   4797.34% |          2.25 |       0.02x |     -97.96% |
| ryml_json_tree_inplace_reuse_nofilter            |  174.67 |   48.94x |   4793.85% |          2.25 |       0.02x |     -97.96% |
| ryml_json_tree_inplace_reserve                   |  176.24 |   49.38x |   4837.88% |          2.23 |       0.02x |     -97.97% |
| ryml_json_tree_inplace                           |  176.77 |   49.53x |   4852.67% |          2.22 |       0.02x |     -97.98% |
| ryml_json_tree_arena_nofilter_reserve            |  174.87 |   48.99x |   4799.42% |          2.25 |       0.02x |     -97.96% |
| ryml_json_tree_arena_nofilter                    |  174.59 |   48.92x |   4791.72% |          2.25 |       0.02x |     -97.96% |
| ryml_json_tree_arena_reuse_reserve               |  173.50 |   48.61x |   4761.10% |          2.27 |       0.02x |     -97.94% |
| ryml_json_tree_arena_reuse                       |  172.88 |   48.44x |   4743.78% |          2.27 |       0.02x |     -97.94% |
| ryml_json_tree_arena_reuse_nofilter_reserve      |  171.96 |   48.18x |   4717.83% |          2.29 |       0.02x |     -97.92% |
| ryml_json_tree_arena_reuse_nofilter              |  172.38 |   48.30x |   4729.58% |          2.28 |       0.02x |     -97.93% |
| ryml_json_tree_arena_reserve                     |  174.63 |   48.93x |   4792.86% |          2.25 |       0.02x |     -97.96% |
| ryml_json_tree_arena                             |  174.76 |   48.96x |   4796.29% |          2.25 |       0.02x |     -97.96% |
| libyaml_arena                                    |   23.11 |    6.48x |    547.60% |         17.00 |       0.15x |     -84.56% |
| libyaml_arena_reuse                              |   26.00 |    7.29x |    628.54% |         15.11 |       0.14x |     -86.27% |
| libfyaml_arena                                   |   16.73 |    4.69x |    368.71% |         23.49 |       0.21x |     -78.66% |
| yamlcpp_arena                                    |    3.57 |    1.00x |      0.00% |        110.11 |       1.00x |       0.00% |
| rapidjson_arena                                  |  395.78 |  110.89x |  10988.93% |          0.99 |       0.01x |     -99.10% |
| rapidjson_inplace                                |  418.08 |  117.14x |  11613.56% |          0.94 |       0.01x |     -99.15% |
| sajson_arena                                     |  218.10 |   61.11x |   6010.68% |          1.80 |       0.02x |     -98.36% |
| sajson_inplace                                   |  219.82 |   61.59x |   6058.90% |          1.79 |       0.02x |     -98.38% |
| jsoncpp_arena                                    |   32.70 |    9.16x |    816.06% |         12.02 |       0.11x |     -89.08% |
| nlohmann_arena                                   |   69.43 |   19.45x |   1845.33% |          5.66 |       0.05x |     -94.86% |
+--------------------------------------------------+---------+----------+------------+---------------+-------------+-------------+
```

