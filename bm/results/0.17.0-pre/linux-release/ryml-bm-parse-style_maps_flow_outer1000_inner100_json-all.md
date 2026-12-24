## parse benchmark: style_maps_flow_outer1000_inner100_json

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-style_maps_flow_outer1000_inner100_json-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-style_maps_flow_outer1000_inner100_json-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: style_maps_flow_outer1000_inner100_json

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-style_maps_flow_outer1000_inner100_json-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-style_maps_flow_outer1000_inner100_json-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_maps_flow_outer1000_inner100_json: MB/s](./ryml-bm-parse-style_maps_flow_outer1000_inner100_json-all-mega_bytes_per_second.png)](./ryml-bm-parse-style_maps_flow_outer1000_inner100_json-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_maps_flow_outer1000_inner100_json: CPU time](./ryml-bm-parse-style_maps_flow_outer1000_inner100_json-all-cpu_time_ms.png)](./ryml-bm-parse-style_maps_flow_outer1000_inner100_json-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                   parse benchmark: style_maps_flow_outer1000_inner100_json                                  |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  117.33 |  32.21x | 3121.30% |          6.67 |       0.03x |     -96.90% |
| ryml_yaml_ievt_resize_inplace_nofilter           |   64.53 |  17.72x | 1671.67% |         12.13 |       0.06x |     -94.36% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  119.09 |  32.70x | 3169.56% |          6.58 |       0.03x |     -96.94% |
| ryml_yaml_ievt_resize_inplace_reuse              |  119.49 |  32.81x | 3180.73% |          6.55 |       0.03x |     -96.95% |
| ryml_yaml_ievt_resize_inplace_reserve            |  119.56 |  32.82x | 3182.44% |          6.55 |       0.03x |     -96.95% |
| ryml_yaml_ievt_resize_inplace                    |   65.21 |  17.90x | 1690.33% |         12.01 |       0.06x |     -94.41% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  138.25 |  37.96x | 3695.76% |          5.66 |       0.03x |     -97.37% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |   47.00 |  12.90x | 1190.27% |         16.66 |       0.08x |     -92.25% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  138.44 |  38.01x | 3701.00% |          5.66 |       0.03x |     -97.37% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  138.11 |  37.92x | 3691.80% |          5.67 |       0.03x |     -97.36% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  138.63 |  38.06x | 3706.06% |          5.65 |       0.03x |     -97.37% |
| ryml_yaml_ievt_noresize_inplace                  |   70.21 |  19.28x | 1827.74% |         11.15 |       0.05x |     -94.81% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  123.86 |  34.01x | 3300.71% |          6.32 |       0.03x |     -97.06% |
| ryml_yaml_tree_inplace_nofilter                  |  123.88 |  34.01x | 3301.23% |          6.32 |       0.03x |     -97.06% |
| ryml_yaml_tree_inplace_reuse_reserve             |  123.57 |  33.93x | 3292.64% |          6.34 |       0.03x |     -97.05% |
| ryml_yaml_tree_inplace_reuse                     |  123.87 |  34.01x | 3300.95% |          6.32 |       0.03x |     -97.06% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  123.12 |  33.80x | 3280.38% |          6.36 |       0.03x |     -97.04% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  122.74 |  33.70x | 3269.90% |          6.38 |       0.03x |     -97.03% |
| ryml_yaml_tree_inplace_reserve                   |  123.76 |  33.98x | 3297.97% |          6.33 |       0.03x |     -97.06% |
| ryml_yaml_tree_inplace                           |  123.60 |  33.93x | 3293.48% |          6.33 |       0.03x |     -97.05% |
| ryml_yaml_tree_arena_nofilter_reserve            |  122.71 |  33.69x | 3269.10% |          6.38 |       0.03x |     -97.03% |
| ryml_yaml_tree_arena_nofilter                    |  122.84 |  33.73x | 3272.57% |          6.37 |       0.03x |     -97.03% |
| ryml_yaml_tree_arena_reuse_reserve               |  122.79 |  33.71x | 3271.31% |          6.38 |       0.03x |     -97.03% |
| ryml_yaml_tree_arena_reuse                       |  122.71 |  33.69x | 3269.15% |          6.38 |       0.03x |     -97.03% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  120.82 |  33.17x | 3217.15% |          6.48 |       0.03x |     -96.99% |
| ryml_yaml_tree_arena_reuse_nofilter              |  121.98 |  33.49x | 3249.01% |          6.42 |       0.03x |     -97.01% |
| ryml_yaml_tree_arena_reserve                     |  122.69 |  33.68x | 3268.37% |          6.38 |       0.03x |     -97.03% |
| ryml_yaml_tree_arena                             |  122.11 |  33.52x | 3252.43% |          6.41 |       0.03x |     -97.02% |
| libyaml_arena                                    |   24.30 |   6.67x |  567.07% |         32.23 |       0.15x |     -85.01% |
| libyaml_arena_reuse                              |   25.61 |   7.03x |  603.23% |         30.57 |       0.14x |     -85.78% |
| libfyaml_arena                                   |    4.01 |   1.10x |   10.10% |        195.26 |       0.91x |      -9.17% |
| yamlcpp_arena                                    |    3.64 |   1.00x |    0.00% |        214.98 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

