## parse benchmark: seq-c4k

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-seq-c4k-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-seq-c4k-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: seq-c4k

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-seq-c4k-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-seq-c4k-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-c4k: MB/s](./ryml-bm-parse-seq-c4k-all-mega_bytes_per_second.png)](./ryml-bm-parse-seq-c4k-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-c4k: CPU time](./ryml-bm-parse-seq-c4k-all-cpu_time_ms.png)](./ryml-bm-parse-seq-c4k-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                   parse benchmark: seq-c4k                                                  |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  496.68 |  33.60x | 3259.98% |          1.65 |       0.03x |     -97.02% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  239.79 |  16.22x | 1522.14% |          3.42 |       0.06x |     -93.84% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  495.51 |  33.52x | 3252.08% |          1.65 |       0.03x |     -97.02% |
| ryml_yaml_ievt_resize_inplace_reuse              |  496.65 |  33.60x | 3259.78% |          1.65 |       0.03x |     -97.02% |
| ryml_yaml_ievt_resize_inplace_reserve            |  498.31 |  33.71x | 3271.03% |          1.65 |       0.03x |     -97.03% |
| ryml_yaml_ievt_resize_inplace                    |  250.39 |  16.94x | 1593.88% |          3.27 |       0.06x |     -94.10% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  503.87 |  34.09x | 3308.65% |          1.63 |       0.03x |     -97.07% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  169.46 |  11.46x | 1046.40% |          4.84 |       0.09x |     -91.28% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  505.88 |  34.22x | 3322.23% |          1.62 |       0.03x |     -97.08% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  502.21 |  33.97x | 3297.42% |          1.63 |       0.03x |     -97.06% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  501.93 |  33.95x | 3295.49% |          1.63 |       0.03x |     -97.05% |
| ryml_yaml_ievt_noresize_inplace                  |  251.26 |  17.00x | 1599.76% |          3.26 |       0.06x |     -94.12% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  501.49 |  33.93x | 3292.51% |          1.63 |       0.03x |     -97.05% |
| ryml_yaml_tree_inplace_nofilter                  |  500.39 |  33.85x | 3285.08% |          1.64 |       0.03x |     -97.05% |
| ryml_yaml_tree_inplace_reuse_reserve             |  497.86 |  33.68x | 3267.97% |          1.65 |       0.03x |     -97.03% |
| ryml_yaml_tree_inplace_reuse                     |  497.56 |  33.66x | 3265.96% |          1.65 |       0.03x |     -97.03% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  499.87 |  33.82x | 3281.54% |          1.64 |       0.03x |     -97.04% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  497.20 |  33.64x | 3263.52% |          1.65 |       0.03x |     -97.03% |
| ryml_yaml_tree_inplace_reserve                   |  486.95 |  32.94x | 3194.14% |          1.68 |       0.03x |     -96.96% |
| ryml_yaml_tree_inplace                           |  495.75 |  33.54x | 3253.68% |          1.65 |       0.03x |     -97.02% |
| ryml_yaml_tree_arena_nofilter_reserve            |  486.19 |  32.89x | 3189.04% |          1.69 |       0.03x |     -96.96% |
| ryml_yaml_tree_arena_nofilter                    |  477.42 |  32.30x | 3129.67% |          1.72 |       0.03x |     -96.90% |
| ryml_yaml_tree_arena_reuse_reserve               |  472.62 |  31.97x | 3097.20% |          1.73 |       0.03x |     -96.87% |
| ryml_yaml_tree_arena_reuse                       |  471.23 |  31.88x | 3087.79% |          1.74 |       0.03x |     -96.86% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  488.46 |  33.04x | 3204.36% |          1.68 |       0.03x |     -96.97% |
| ryml_yaml_tree_arena_reuse_nofilter              |  487.44 |  32.97x | 3197.48% |          1.68 |       0.03x |     -96.97% |
| ryml_yaml_tree_arena_reserve                     |  484.02 |  32.74x | 3174.34% |          1.69 |       0.03x |     -96.95% |
| ryml_yaml_tree_arena                             |  485.54 |  32.85x | 3184.65% |          1.69 |       0.03x |     -96.96% |
| libyaml_arena                                    |  104.58 |   7.07x |  607.49% |          7.84 |       0.14x |     -85.87% |
| libyaml_arena_reuse                              |  104.53 |   7.07x |  607.16% |          7.84 |       0.14x |     -85.86% |
| libfyaml_arena                                   |  209.09 |  14.14x | 1314.46% |          3.92 |       0.07x |     -92.93% |
| yamlcpp_arena                                    |   14.78 |   1.00x |    0.00% |         55.46 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

