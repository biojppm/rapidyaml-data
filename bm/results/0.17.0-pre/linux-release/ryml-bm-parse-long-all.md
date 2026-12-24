## parse benchmark: long

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-long-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-long-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: long

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-long-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-long-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-long: MB/s](./ryml-bm-parse-long-all-mega_bytes_per_second.png)](./ryml-bm-parse-long-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-long: CPU time](./ryml-bm-parse-long-all-cpu_time_ms.png)](./ryml-bm-parse-long-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                    parse benchmark: long                                                    |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  516.63 |  35.14x | 3413.72% |          1.55 |       0.03x |     -97.15% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  258.29 |  17.57x | 1656.70% |          3.10 |       0.06x |     -94.31% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  515.86 |  35.09x | 3408.53% |          1.55 |       0.03x |     -97.15% |
| ryml_yaml_ievt_resize_inplace_reuse              |  508.92 |  34.61x | 3361.34% |          1.57 |       0.03x |     -97.11% |
| ryml_yaml_ievt_resize_inplace_reserve            |  509.14 |  34.63x | 3362.85% |          1.57 |       0.03x |     -97.11% |
| ryml_yaml_ievt_resize_inplace                    |  255.45 |  17.37x | 1637.37% |          3.13 |       0.06x |     -94.24% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  517.44 |  35.19x | 3419.28% |          1.55 |       0.03x |     -97.16% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  173.16 |  11.78x | 1077.70% |          4.62 |       0.08x |     -91.51% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  517.95 |  35.23x | 3422.75% |          1.54 |       0.03x |     -97.16% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  509.84 |  34.68x | 3367.60% |          1.57 |       0.03x |     -97.12% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  510.33 |  34.71x | 3370.91% |          1.57 |       0.03x |     -97.12% |
| ryml_yaml_ievt_noresize_inplace                  |  255.36 |  17.37x | 1636.81% |          3.13 |       0.06x |     -94.24% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  513.55 |  34.93x | 3392.79% |          1.56 |       0.03x |     -97.14% |
| ryml_yaml_tree_inplace_nofilter                  |  514.32 |  34.98x | 3398.02% |          1.56 |       0.03x |     -97.14% |
| ryml_yaml_tree_inplace_reuse_reserve             |  505.15 |  34.36x | 3335.66% |          1.58 |       0.03x |     -97.09% |
| ryml_yaml_tree_inplace_reuse                     |  504.26 |  34.30x | 3329.60% |          1.59 |       0.03x |     -97.08% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  512.99 |  34.89x | 3388.98% |          1.56 |       0.03x |     -97.13% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  512.95 |  34.89x | 3388.74% |          1.56 |       0.03x |     -97.13% |
| ryml_yaml_tree_inplace_reserve                   |  504.54 |  34.32x | 3331.55% |          1.59 |       0.03x |     -97.09% |
| ryml_yaml_tree_inplace                           |  504.81 |  34.33x | 3333.33% |          1.59 |       0.03x |     -97.09% |
| ryml_yaml_tree_arena_nofilter_reserve            |  498.12 |  33.88x | 3287.85% |          1.61 |       0.03x |     -97.05% |
| ryml_yaml_tree_arena_nofilter                    |  496.82 |  33.79x | 3279.02% |          1.61 |       0.03x |     -97.04% |
| ryml_yaml_tree_arena_reuse_reserve               |  490.74 |  33.38x | 3237.68% |          1.63 |       0.03x |     -97.00% |
| ryml_yaml_tree_arena_reuse                       |  491.27 |  33.41x | 3241.29% |          1.63 |       0.03x |     -97.01% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  500.13 |  34.02x | 3301.53% |          1.60 |       0.03x |     -97.06% |
| ryml_yaml_tree_arena_reuse_nofilter              |  499.94 |  34.00x | 3300.24% |          1.60 |       0.03x |     -97.06% |
| ryml_yaml_tree_arena_reserve                     |  491.29 |  33.41x | 3241.43% |          1.63 |       0.03x |     -97.01% |
| ryml_yaml_tree_arena                             |  492.54 |  33.50x | 3249.90% |          1.62 |       0.03x |     -97.01% |
| libyaml_arena                                    |  182.79 |  12.43x | 1143.21% |          4.38 |       0.08x |     -91.96% |
| libyaml_arena_reuse                              |  182.10 |  12.39x | 1138.51% |          4.39 |       0.08x |     -91.93% |
| libfyaml_arena                                   |  185.76 |  12.63x | 1163.39% |          4.31 |       0.08x |     -92.08% |
| yamlcpp_arena                                    |   14.70 |   1.00x |    0.00% |         54.43 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

