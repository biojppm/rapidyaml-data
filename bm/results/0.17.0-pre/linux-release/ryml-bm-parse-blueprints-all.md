## parse benchmark: blueprints

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-blueprints-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-blueprints-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: blueprints

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-blueprints-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-blueprints-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-blueprints: MB/s](./ryml-bm-parse-blueprints-all-mega_bytes_per_second.png)](./ryml-bm-parse-blueprints-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-blueprints: CPU time](./ryml-bm-parse-blueprints-all-cpu_time_ms.png)](./ryml-bm-parse-blueprints-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                 parse benchmark: blueprints                                                 |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  199.84 |  26.91x | 2591.04% |         26.25 |       0.04x |     -96.28% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  105.45 |  14.20x | 1319.96% |         49.75 |       0.07x |     -92.96% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  197.11 |  26.54x | 2554.27% |         26.62 |       0.04x |     -96.23% |
| ryml_yaml_ievt_resize_inplace_reuse              |  199.73 |  26.90x | 2589.58% |         26.27 |       0.04x |     -96.28% |
| ryml_yaml_ievt_resize_inplace_reserve            |  200.17 |  26.96x | 2595.51% |         26.21 |       0.04x |     -96.29% |
| ryml_yaml_ievt_resize_inplace                    |  106.29 |  14.31x | 1331.27% |         49.36 |       0.07x |     -93.01% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  212.63 |  28.63x | 2763.24% |         24.67 |       0.03x |     -96.51% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |   73.44 |   9.89x |  888.95% |         71.44 |       0.10x |     -89.89% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  213.27 |  28.72x | 2771.88% |         24.60 |       0.03x |     -96.52% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  212.57 |  28.62x | 2762.46% |         24.68 |       0.03x |     -96.51% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  212.37 |  28.60x | 2759.80% |         24.70 |       0.03x |     -96.50% |
| ryml_yaml_ievt_noresize_inplace                  |  106.60 |  14.35x | 1335.44% |         49.22 |       0.07x |     -93.03% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  191.79 |  25.83x | 2482.66% |         27.35 |       0.04x |     -96.13% |
| ryml_yaml_tree_inplace_nofilter                  |  178.12 |  23.98x | 2298.47% |         29.45 |       0.04x |     -95.83% |
| ryml_yaml_tree_inplace_reuse_reserve             |  194.50 |  26.19x | 2519.06% |         26.97 |       0.04x |     -96.18% |
| ryml_yaml_tree_inplace_reuse                     |  195.01 |  26.26x | 2525.94% |         26.90 |       0.04x |     -96.19% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  195.08 |  26.27x | 2526.92% |         26.89 |       0.04x |     -96.19% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  192.39 |  25.91x | 2490.65% |         27.27 |       0.04x |     -96.14% |
| ryml_yaml_tree_inplace_reserve                   |  188.19 |  25.34x | 2434.20% |         27.88 |       0.04x |     -96.05% |
| ryml_yaml_tree_inplace                           |  174.12 |  23.45x | 2244.68% |         30.13 |       0.04x |     -95.74% |
| ryml_yaml_tree_arena_nofilter_reserve            |  182.42 |  24.56x | 2356.41% |         28.76 |       0.04x |     -95.93% |
| ryml_yaml_tree_arena_nofilter                    |  171.14 |  23.05x | 2204.50% |         30.66 |       0.04x |     -95.66% |
| ryml_yaml_tree_arena_reuse_reserve               |  188.43 |  25.37x | 2437.40% |         27.84 |       0.04x |     -96.06% |
| ryml_yaml_tree_arena_reuse                       |  188.68 |  25.41x | 2440.76% |         27.80 |       0.04x |     -96.06% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  190.64 |  25.67x | 2467.12% |         27.52 |       0.04x |     -96.10% |
| ryml_yaml_tree_arena_reuse_nofilter              |  176.27 |  23.74x | 2273.66% |         29.76 |       0.04x |     -95.79% |
| ryml_yaml_tree_arena_reserve                     |  187.92 |  25.30x | 2430.49% |         27.92 |       0.04x |     -96.05% |
| ryml_yaml_tree_arena                             |  174.60 |  23.51x | 2251.13% |         30.05 |       0.04x |     -95.75% |
| libyaml_arena                                    |   55.59 |   7.49x |  648.63% |         94.37 |       0.13x |     -86.64% |
| libyaml_arena_reuse                              |   67.56 |   9.10x |  809.73% |         77.66 |       0.11x |     -89.01% |
| libfyaml_arena                                   |    5.00 |   0.67x |  -32.63% |       1048.62 |       1.48x |      48.43% |
| yamlcpp_arena                                    |    7.43 |   1.00x |    0.00% |        706.46 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

