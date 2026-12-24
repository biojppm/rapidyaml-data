## parse benchmark: seq-c1k

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-seq-c1k-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-seq-c1k-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: seq-c1k

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-seq-c1k-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-seq-c1k-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-c1k: MB/s](./ryml-bm-parse-seq-c1k-all-mega_bytes_per_second.png)](./ryml-bm-parse-seq-c1k-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-c1k: CPU time](./ryml-bm-parse-seq-c1k-all-cpu_time_ms.png)](./ryml-bm-parse-seq-c1k-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                   parse benchmark: seq-c1k                                                  |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  497.64 |  33.91x | 3291.03% |          1.65 |       0.03x |     -97.05% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  249.87 |  17.03x | 1602.67% |          3.29 |       0.06x |     -94.13% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  493.87 |  33.65x | 3265.32% |          1.66 |       0.03x |     -97.03% |
| ryml_yaml_ievt_resize_inplace_reuse              |  492.94 |  33.59x | 3259.00% |          1.67 |       0.03x |     -97.02% |
| ryml_yaml_ievt_resize_inplace_reserve            |  497.37 |  33.89x | 3289.16% |          1.65 |       0.03x |     -97.05% |
| ryml_yaml_ievt_resize_inplace                    |  247.84 |  16.89x | 1588.82% |          3.32 |       0.06x |     -94.08% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  496.89 |  33.86x | 3285.89% |          1.65 |       0.03x |     -97.05% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  165.66 |  11.29x | 1028.82% |          4.96 |       0.09x |     -91.14% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  494.80 |  33.72x | 3271.66% |          1.66 |       0.03x |     -97.03% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  494.87 |  33.72x | 3272.12% |          1.66 |       0.03x |     -97.03% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  496.27 |  33.82x | 3281.67% |          1.66 |       0.03x |     -97.04% |
| ryml_yaml_ievt_noresize_inplace                  |  244.08 |  16.63x | 1563.16% |          3.37 |       0.06x |     -93.99% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  483.02 |  32.91x | 3191.37% |          1.70 |       0.03x |     -96.96% |
| ryml_yaml_tree_inplace_nofilter                  |  484.54 |  33.02x | 3201.71% |          1.70 |       0.03x |     -96.97% |
| ryml_yaml_tree_inplace_reuse_reserve             |  482.98 |  32.91x | 3191.07% |          1.70 |       0.03x |     -96.96% |
| ryml_yaml_tree_inplace_reuse                     |  471.79 |  32.15x | 3114.84% |          1.74 |       0.03x |     -96.89% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  470.52 |  32.06x | 3106.22% |          1.75 |       0.03x |     -96.88% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  474.19 |  32.31x | 3131.20% |          1.73 |       0.03x |     -96.91% |
| ryml_yaml_tree_inplace_reserve                   |  478.70 |  32.62x | 3161.97% |          1.72 |       0.03x |     -96.93% |
| ryml_yaml_tree_inplace                           |  486.39 |  33.14x | 3214.36% |          1.69 |       0.03x |     -96.98% |
| ryml_yaml_tree_arena_nofilter_reserve            |  427.45 |  29.13x | 2812.74% |          1.92 |       0.03x |     -96.57% |
| ryml_yaml_tree_arena_nofilter                    |  432.52 |  29.47x | 2847.29% |          1.90 |       0.03x |     -96.61% |
| ryml_yaml_tree_arena_reuse_reserve               |  475.98 |  32.43x | 3143.42% |          1.73 |       0.03x |     -96.92% |
| ryml_yaml_tree_arena_reuse                       |  471.39 |  32.12x | 3112.14% |          1.74 |       0.03x |     -96.89% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  478.18 |  32.58x | 3158.38% |          1.72 |       0.03x |     -96.93% |
| ryml_yaml_tree_arena_reuse_nofilter              |  431.35 |  29.39x | 2839.31% |          1.90 |       0.03x |     -96.60% |
| ryml_yaml_tree_arena_reserve                     |  425.01 |  28.96x | 2796.06% |          1.93 |       0.03x |     -96.55% |
| ryml_yaml_tree_arena                             |  431.00 |  29.37x | 2836.87% |          1.91 |       0.03x |     -96.60% |
| libyaml_arena                                    |  101.04 |   6.89x |  588.53% |          8.13 |       0.15x |     -85.48% |
| libyaml_arena_reuse                              |  101.21 |   6.90x |  589.69% |          8.12 |       0.14x |     -85.50% |
| libfyaml_arena                                   |  200.56 |  13.67x | 1266.68% |          4.10 |       0.07x |     -92.68% |
| yamlcpp_arena                                    |   14.68 |   1.00x |    0.00% |         55.99 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

