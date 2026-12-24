## parse benchmark: seq-e1k

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-seq-e1k-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-seq-e1k-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: seq-e1k

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-seq-e1k-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-seq-e1k-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-e1k: MB/s](./ryml-bm-parse-seq-e1k-all-mega_bytes_per_second.png)](./ryml-bm-parse-seq-e1k-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-e1k: CPU time](./ryml-bm-parse-seq-e1k-all-cpu_time_ms.png)](./ryml-bm-parse-seq-e1k-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                   parse benchmark: seq-e1k                                                  |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  478.16 |  32.60x | 3159.72% |          1.72 |       0.03x |     -96.93% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  247.89 |  16.90x | 1589.90% |          3.31 |       0.06x |     -94.08% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  475.72 |  32.43x | 3143.09% |          1.73 |       0.03x |     -96.92% |
| ryml_yaml_ievt_resize_inplace_reuse              |  489.83 |  33.39x | 3239.31% |          1.68 |       0.03x |     -97.01% |
| ryml_yaml_ievt_resize_inplace_reserve            |  486.02 |  33.13x | 3213.29% |          1.69 |       0.03x |     -96.98% |
| ryml_yaml_ievt_resize_inplace                    |  245.77 |  16.76x | 1575.50% |          3.34 |       0.06x |     -94.03% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  495.14 |  33.75x | 3275.47% |          1.66 |       0.03x |     -97.04% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  162.97 |  11.11x | 1011.02% |          5.04 |       0.09x |     -91.00% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  489.12 |  33.34x | 3234.42% |          1.68 |       0.03x |     -97.00% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  477.50 |  32.55x | 3155.23% |          1.72 |       0.03x |     -96.93% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  485.45 |  33.09x | 3209.42% |          1.69 |       0.03x |     -96.98% |
| ryml_yaml_ievt_noresize_inplace                  |  244.99 |  16.70x | 1570.17% |          3.35 |       0.06x |     -94.01% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  486.88 |  33.19x | 3219.19% |          1.69 |       0.03x |     -96.99% |
| ryml_yaml_tree_inplace_nofilter                  |  485.00 |  33.06x | 3206.33% |          1.69 |       0.03x |     -96.98% |
| ryml_yaml_tree_inplace_reuse_reserve             |  488.01 |  33.27x | 3226.90% |          1.68 |       0.03x |     -96.99% |
| ryml_yaml_tree_inplace_reuse                     |  487.70 |  33.25x | 3224.78% |          1.68 |       0.03x |     -96.99% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  488.32 |  33.29x | 3228.99% |          1.68 |       0.03x |     -97.00% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  488.80 |  33.32x | 3232.30% |          1.68 |       0.03x |     -97.00% |
| ryml_yaml_tree_inplace_reserve                   |  489.28 |  33.36x | 3235.55% |          1.68 |       0.03x |     -97.00% |
| ryml_yaml_tree_inplace                           |  489.13 |  33.35x | 3234.52% |          1.68 |       0.03x |     -97.00% |
| ryml_yaml_tree_arena_nofilter_reserve            |  425.31 |  28.99x | 2799.46% |          1.93 |       0.03x |     -96.55% |
| ryml_yaml_tree_arena_nofilter                    |  477.28 |  32.54x | 3153.75% |          1.72 |       0.03x |     -96.93% |
| ryml_yaml_tree_arena_reuse_reserve               |  476.01 |  32.45x | 3145.07% |          1.73 |       0.03x |     -96.92% |
| ryml_yaml_tree_arena_reuse                       |  475.80 |  32.44x | 3143.65% |          1.73 |       0.03x |     -96.92% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  476.52 |  32.49x | 3148.56% |          1.72 |       0.03x |     -96.92% |
| ryml_yaml_tree_arena_reuse_nofilter              |  475.59 |  32.42x | 3142.20% |          1.73 |       0.03x |     -96.92% |
| ryml_yaml_tree_arena_reserve                     |  424.30 |  28.93x | 2792.54% |          1.94 |       0.03x |     -96.54% |
| ryml_yaml_tree_arena                             |  476.62 |  32.49x | 3149.23% |          1.72 |       0.03x |     -96.92% |
| libyaml_arena                                    |  102.28 |   6.97x |  597.30% |          8.03 |       0.14x |     -85.66% |
| libyaml_arena_reuse                              |  100.95 |   6.88x |  588.18% |          8.14 |       0.15x |     -85.47% |
| libfyaml_arena                                   |  200.61 |  13.68x | 1267.58% |          4.10 |       0.07x |     -92.69% |
| yamlcpp_arena                                    |   14.67 |   1.00x |    0.00% |         56.01 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

