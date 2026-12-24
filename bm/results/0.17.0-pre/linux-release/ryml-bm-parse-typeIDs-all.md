## parse benchmark: typeIDs

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-typeIDs-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-typeIDs-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: typeIDs

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-typeIDs-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-typeIDs-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-typeIDs: MB/s](./ryml-bm-parse-typeIDs-all-mega_bytes_per_second.png)](./ryml-bm-parse-typeIDs-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-typeIDs: CPU time](./ryml-bm-parse-typeIDs-all-cpu_time_ms.png)](./ryml-bm-parse-typeIDs-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                   parse benchmark: typeIDs                                                  |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  426.23 |  31.29x | 3028.69% |        186.18 |       0.03x |     -96.80% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  242.87 |  17.83x | 1682.74% |        326.75 |       0.06x |     -94.39% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  424.89 |  31.19x | 3018.91% |        186.77 |       0.03x |     -96.79% |
| ryml_yaml_ievt_resize_inplace_reuse              |  258.81 |  19.00x | 1799.81% |        306.62 |       0.05x |     -94.74% |
| ryml_yaml_ievt_resize_inplace_reserve            |  257.85 |  18.93x | 1792.71% |        307.77 |       0.05x |     -94.72% |
| ryml_yaml_ievt_resize_inplace                    |  172.27 |  12.65x | 1164.53% |        460.65 |       0.08x |     -92.09% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  445.67 |  32.71x | 3171.44% |        178.06 |       0.03x |     -96.94% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  177.88 |  13.06x | 1205.74% |        446.12 |       0.08x |     -92.34% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  446.53 |  32.78x | 3177.74% |        177.72 |       0.03x |     -96.95% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  264.48 |  19.41x | 1841.36% |        300.05 |       0.05x |     -94.85% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  262.87 |  19.30x | 1829.55% |        301.89 |       0.05x |     -94.82% |
| ryml_yaml_ievt_noresize_inplace                  |  131.58 |   9.66x |  865.85% |        603.11 |       0.10x |     -89.65% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  416.96 |  30.61x | 2960.67% |        190.32 |       0.03x |     -96.73% |
| ryml_yaml_tree_inplace_nofilter                  |  413.50 |  30.35x | 2935.27% |        191.91 |       0.03x |     -96.71% |
| ryml_yaml_tree_inplace_reuse_reserve             |  259.05 |  19.02x | 1801.54% |        306.34 |       0.05x |     -94.74% |
| ryml_yaml_tree_inplace_reuse                     |  259.15 |  19.02x | 1802.24% |        306.22 |       0.05x |     -94.74% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  426.77 |  31.33x | 3032.70% |        185.95 |       0.03x |     -96.81% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  426.40 |  31.30x | 3029.99% |        186.11 |       0.03x |     -96.81% |
| ryml_yaml_tree_inplace_reserve                   |  254.66 |  18.69x | 1769.34% |        311.61 |       0.05x |     -94.65% |
| ryml_yaml_tree_inplace                           |  254.61 |  18.69x | 1768.96% |        311.68 |       0.05x |     -94.65% |
| ryml_yaml_tree_arena_nofilter_reserve            |  362.37 |  26.60x | 2559.97% |        218.99 |       0.04x |     -96.24% |
| ryml_yaml_tree_arena_nofilter                    |  381.14 |  27.98x | 2697.70% |        208.21 |       0.04x |     -96.43% |
| ryml_yaml_tree_arena_reuse_reserve               |  254.47 |  18.68x | 1767.89% |        311.86 |       0.05x |     -94.65% |
| ryml_yaml_tree_arena_reuse                       |  253.73 |  18.62x | 1762.45% |        312.77 |       0.05x |     -94.63% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  411.83 |  30.23x | 2923.04% |        192.69 |       0.03x |     -96.69% |
| ryml_yaml_tree_arena_reuse_nofilter              |  366.09 |  26.87x | 2587.27% |        216.77 |       0.04x |     -96.28% |
| ryml_yaml_tree_arena_reserve                     |  232.07 |  17.04x | 1603.53% |        341.94 |       0.06x |     -94.13% |
| ryml_yaml_tree_arena                             |  237.63 |  17.44x | 1644.33% |        333.95 |       0.06x |     -94.27% |
| libyaml_arena                                    |  101.38 |   7.44x |  644.19% |        782.75 |       0.13x |     -86.56% |
| libyaml_arena_reuse                              |  100.59 |   7.38x |  638.37% |        788.92 |       0.14x |     -86.46% |
| libfyaml_arena                                   |    0.00 |   0.00x | -100.00% |          0.00 |       0.00x |    -100.00% |
| yamlcpp_arena                                    |   13.62 |   1.00x |    0.00% |       5825.13 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

