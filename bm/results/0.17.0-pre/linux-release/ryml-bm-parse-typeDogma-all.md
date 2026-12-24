## parse benchmark: typeDogma

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-typeDogma-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-typeDogma-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: typeDogma

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-typeDogma-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-typeDogma-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-typeDogma: MB/s](./ryml-bm-parse-typeDogma-all-mega_bytes_per_second.png)](./ryml-bm-parse-typeDogma-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-typeDogma: CPU time](./ryml-bm-parse-typeDogma-all-cpu_time_ms.png)](./ryml-bm-parse-typeDogma-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                  parse benchmark: typeDogma                                                 |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  159.48 |  30.40x | 2939.55% |        134.87 |       0.03x |     -96.71% |
| ryml_yaml_ievt_resize_inplace_nofilter           |   91.70 |  17.48x | 1647.64% |        234.57 |       0.06x |     -94.28% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  159.04 |  30.31x | 2931.14% |        135.25 |       0.03x |     -96.70% |
| ryml_yaml_ievt_resize_inplace_reuse              |  151.69 |  28.91x | 2791.16% |        141.79 |       0.03x |     -96.54% |
| ryml_yaml_ievt_resize_inplace_reserve            |  157.46 |  30.01x | 2901.09% |        136.60 |       0.03x |     -96.67% |
| ryml_yaml_ievt_resize_inplace                    |   87.20 |  16.62x | 1562.04% |        246.65 |       0.06x |     -93.98% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  171.63 |  32.71x | 3171.14% |        125.32 |       0.03x |     -96.94% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |   63.19 |  12.04x | 1104.33% |        340.40 |       0.08x |     -91.70% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  168.82 |  32.18x | 3117.60% |        127.41 |       0.03x |     -96.89% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  172.78 |  32.93x | 3192.96% |        124.49 |       0.03x |     -96.96% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  173.31 |  33.03x | 3203.06% |        124.11 |       0.03x |     -96.97% |
| ryml_yaml_ievt_noresize_inplace                  |   86.47 |  16.48x | 1547.99% |        248.76 |       0.06x |     -93.93% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  142.12 |  27.09x | 2608.62% |        151.35 |       0.04x |     -96.31% |
| ryml_yaml_tree_inplace_nofilter                  |  117.67 |  22.43x | 2142.59% |        182.80 |       0.04x |     -95.54% |
| ryml_yaml_tree_inplace_reuse_reserve             |  152.01 |  28.97x | 2797.25% |        141.50 |       0.03x |     -96.55% |
| ryml_yaml_tree_inplace_reuse                     |  151.73 |  28.92x | 2791.90% |        141.76 |       0.03x |     -96.54% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  149.29 |  28.45x | 2745.27% |        144.08 |       0.04x |     -96.49% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  150.77 |  28.74x | 2773.50% |        142.67 |       0.03x |     -96.52% |
| ryml_yaml_tree_inplace_reserve                   |  144.37 |  27.52x | 2651.57% |        148.99 |       0.04x |     -96.37% |
| ryml_yaml_tree_inplace                           |  130.95 |  24.96x | 2395.83% |        164.25 |       0.04x |     -95.99% |
| ryml_yaml_tree_arena_nofilter_reserve            |  140.73 |  26.82x | 2582.13% |        152.84 |       0.04x |     -96.27% |
| ryml_yaml_tree_arena_nofilter                    |  126.17 |  24.05x | 2304.66% |        170.48 |       0.04x |     -95.84% |
| ryml_yaml_tree_arena_reuse_reserve               |  149.07 |  28.41x | 2741.19% |        144.29 |       0.04x |     -96.48% |
| ryml_yaml_tree_arena_reuse                       |  149.34 |  28.46x | 2746.23% |        144.03 |       0.04x |     -96.49% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  147.30 |  28.07x | 2707.34% |        146.03 |       0.04x |     -96.44% |
| ryml_yaml_tree_arena_reuse_nofilter              |  121.61 |  23.18x | 2217.84% |        176.87 |       0.04x |     -95.69% |
| ryml_yaml_tree_arena_reserve                     |  136.30 |  25.98x | 2497.80% |        157.81 |       0.04x |     -96.15% |
| ryml_yaml_tree_arena                             |  108.74 |  20.72x | 1972.39% |        197.81 |       0.05x |     -95.17% |
| libyaml_arena                                    |   38.29 |   7.30x |  629.71% |        561.80 |       0.14x |     -86.30% |
| libyaml_arena_reuse                              |   39.97 |   7.62x |  661.87% |        538.08 |       0.13x |     -86.87% |
| libfyaml_arena                                   |    0.93 |   0.18x |  -82.28% |      23134.90 |       5.64x |     464.34% |
| yamlcpp_arena                                    |    5.25 |   1.00x |    0.00% |       4099.48 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

