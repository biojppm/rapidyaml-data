## parse benchmark: dq-dense1k

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-dq-dense1k-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-dq-dense1k-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: dq-dense1k

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-dq-dense1k-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-dq-dense1k-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dq-dense1k: MB/s](./ryml-bm-parse-dq-dense1k-all-mega_bytes_per_second.png)](./ryml-bm-parse-dq-dense1k-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dq-dense1k: CPU time](./ryml-bm-parse-dq-dense1k-all-cpu_time_ms.png)](./ryml-bm-parse-dq-dense1k-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                 parse benchmark: dq-dense1k                                                 |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  503.01 |  19.33x | 1833.34% |          2.45 |       0.05x |     -94.83% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  252.08 |   9.69x |  868.88% |          4.90 |       0.10x |     -89.68% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  500.02 |  19.22x | 1821.83% |          2.47 |       0.05x |     -94.80% |
| ryml_yaml_ievt_resize_inplace_reuse              |  212.86 |   8.18x |  718.12% |          5.80 |       0.12x |     -87.78% |
| ryml_yaml_ievt_resize_inplace_reserve            |  212.98 |   8.19x |  718.60% |          5.79 |       0.12x |     -87.78% |
| ryml_yaml_ievt_resize_inplace                    |  108.07 |   4.15x |  315.39% |         11.42 |       0.24x |     -75.93% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  500.07 |  19.22x | 1822.03% |          2.47 |       0.05x |     -94.80% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  166.15 |   6.39x |  538.59% |          7.43 |       0.16x |     -84.34% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  503.15 |  19.34x | 1833.89% |          2.45 |       0.05x |     -94.83% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  220.09 |   8.46x |  745.92% |          5.61 |       0.12x |     -88.18% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  220.84 |   8.49x |  748.82% |          5.59 |       0.12x |     -88.22% |
| ryml_yaml_ievt_noresize_inplace                  |  110.45 |   4.25x |  324.51% |         11.17 |       0.24x |     -76.44% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  496.29 |  19.08x | 1807.50% |          2.49 |       0.05x |     -94.76% |
| ryml_yaml_tree_inplace_nofilter                  |  493.94 |  18.98x | 1798.48% |          2.50 |       0.05x |     -94.73% |
| ryml_yaml_tree_inplace_reuse_reserve             |  218.80 |   8.41x |  740.98% |          5.64 |       0.12x |     -88.11% |
| ryml_yaml_tree_inplace_reuse                     |  219.98 |   8.45x |  745.48% |          5.61 |       0.12x |     -88.17% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  494.67 |  19.01x | 1801.28% |          2.49 |       0.05x |     -94.74% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  495.93 |  19.06x | 1806.11% |          2.49 |       0.05x |     -94.75% |
| ryml_yaml_tree_inplace_reserve                   |  219.56 |   8.44x |  743.89% |          5.62 |       0.12x |     -88.15% |
| ryml_yaml_tree_inplace                           |  219.48 |   8.44x |  743.60% |          5.62 |       0.12x |     -88.15% |
| ryml_yaml_tree_arena_nofilter_reserve            |  481.53 |  18.51x | 1750.77% |          2.56 |       0.05x |     -94.60% |
| ryml_yaml_tree_arena_nofilter                    |  482.42 |  18.54x | 1754.18% |          2.56 |       0.05x |     -94.61% |
| ryml_yaml_tree_arena_reuse_reserve               |  216.10 |   8.31x |  730.59% |          5.71 |       0.12x |     -87.96% |
| ryml_yaml_tree_arena_reuse                       |  216.96 |   8.34x |  733.90% |          5.69 |       0.12x |     -88.01% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  480.62 |  18.47x | 1747.29% |          2.57 |       0.05x |     -94.59% |
| ryml_yaml_tree_arena_reuse_nofilter              |  479.77 |  18.44x | 1744.02% |          2.57 |       0.05x |     -94.58% |
| ryml_yaml_tree_arena_reserve                     |  215.74 |   8.29x |  729.20% |          5.72 |       0.12x |     -87.94% |
| ryml_yaml_tree_arena                             |  216.19 |   8.31x |  730.94% |          5.71 |       0.12x |     -87.97% |
| libyaml_arena                                    |  188.46 |   7.24x |  624.35% |          6.55 |       0.14x |     -86.19% |
| libyaml_arena_reuse                              |  188.03 |   7.23x |  622.70% |          6.56 |       0.14x |     -86.16% |
| libfyaml_arena                                   |   69.69 |   2.68x |  167.85% |         17.71 |       0.37x |     -62.67% |
| yamlcpp_arena                                    |   26.02 |   1.00x |    0.00% |         47.43 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

