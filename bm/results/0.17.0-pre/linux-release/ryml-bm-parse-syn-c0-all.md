## parse benchmark: syn-c0

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-syn-c0-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-syn-c0-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: syn-c0

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-syn-c0-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-syn-c0-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-syn-c0: MB/s](./ryml-bm-parse-syn-c0-all-mega_bytes_per_second.png)](./ryml-bm-parse-syn-c0-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-syn-c0: CPU time](./ryml-bm-parse-syn-c0-all-cpu_time_ms.png)](./ryml-bm-parse-syn-c0-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                   parse benchmark: syn-c0                                                   |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  307.69 |  23.38x | 2237.94% |          3.09 |       0.04x |     -95.72% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  160.53 |  12.20x | 1119.78% |          5.92 |       0.08x |     -91.80% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  308.28 |  23.42x | 2242.42% |          3.08 |       0.04x |     -95.73% |
| ryml_yaml_ievt_resize_inplace_reuse              |  142.35 |  10.82x |  981.60% |          6.67 |       0.09x |     -90.75% |
| ryml_yaml_ievt_resize_inplace_reserve            |  142.23 |  10.81x |  980.72% |          6.68 |       0.09x |     -90.75% |
| ryml_yaml_ievt_resize_inplace                    |   73.14 |   5.56x |  455.72% |         12.99 |       0.18x |     -82.01% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  333.85 |  25.37x | 2436.69% |          2.85 |       0.04x |     -96.06% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  111.85 |   8.50x |  749.86% |          8.49 |       0.12x |     -88.23% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  333.18 |  25.32x | 2431.62% |          2.85 |       0.04x |     -96.05% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  145.20 |  11.03x | 1003.32% |          6.54 |       0.09x |     -90.94% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  145.01 |  11.02x | 1001.81% |          6.55 |       0.09x |     -90.92% |
| ryml_yaml_ievt_noresize_inplace                  |   72.68 |   5.52x |  452.24% |         13.07 |       0.18x |     -81.89% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  318.29 |  24.18x | 2318.45% |          2.98 |       0.04x |     -95.87% |
| ryml_yaml_tree_inplace_nofilter                  |  318.21 |  24.18x | 2317.86% |          2.99 |       0.04x |     -95.86% |
| ryml_yaml_tree_inplace_reuse_reserve             |  145.54 |  11.06x | 1005.84% |          6.53 |       0.09x |     -90.96% |
| ryml_yaml_tree_inplace_reuse                     |  146.55 |  11.14x | 1013.56% |          6.48 |       0.09x |     -91.02% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  314.88 |  23.93x | 2292.59% |          3.02 |       0.04x |     -95.82% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  313.99 |  23.86x | 2285.79% |          3.03 |       0.04x |     -95.81% |
| ryml_yaml_tree_inplace_reserve                   |  145.89 |  11.09x | 1008.52% |          6.51 |       0.09x |     -90.98% |
| ryml_yaml_tree_inplace                           |  146.02 |  11.10x | 1009.52% |          6.51 |       0.09x |     -90.99% |
| ryml_yaml_tree_arena_nofilter_reserve            |  310.18 |  23.57x | 2256.87% |          3.06 |       0.04x |     -95.76% |
| ryml_yaml_tree_arena_nofilter                    |  309.97 |  23.55x | 2255.27% |          3.06 |       0.04x |     -95.75% |
| ryml_yaml_tree_arena_reuse_reserve               |  144.40 |  10.97x |  997.18% |          6.58 |       0.09x |     -90.89% |
| ryml_yaml_tree_arena_reuse                       |  144.52 |  10.98x |  998.13% |          6.57 |       0.09x |     -90.89% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  310.46 |  23.59x | 2258.96% |          3.06 |       0.04x |     -95.76% |
| ryml_yaml_tree_arena_reuse_nofilter              |  310.29 |  23.58x | 2257.69% |          3.06 |       0.04x |     -95.76% |
| ryml_yaml_tree_arena_reserve                     |  143.09 |  10.87x |  987.23% |          6.64 |       0.09x |     -90.80% |
| ryml_yaml_tree_arena                             |  144.62 |  10.99x |  998.84% |          6.57 |       0.09x |     -90.90% |
| libyaml_arena                                    |   74.13 |   5.63x |  463.30% |         12.82 |       0.18x |     -82.25% |
| libyaml_arena_reuse                              |   76.41 |   5.81x |  480.61% |         12.43 |       0.17x |     -82.78% |
| libfyaml_arena                                   |    0.14 |   0.01x |  -98.95% |       6854.30 |      94.95x |    9395.05% |
| yamlcpp_arena                                    |   13.16 |   1.00x |    0.00% |         72.19 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

