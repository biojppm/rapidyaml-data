## parse benchmark: seq-late1k

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-seq-late1k-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-seq-late1k-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: seq-late1k

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-seq-late1k-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-seq-late1k-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-late1k: MB/s](./ryml-bm-parse-seq-late1k-all-mega_bytes_per_second.png)](./ryml-bm-parse-seq-late1k-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-late1k: CPU time](./ryml-bm-parse-seq-late1k-all-cpu_time_ms.png)](./ryml-bm-parse-seq-late1k-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                 parse benchmark: seq-late1k                                                 |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  497.94 |  33.85x | 3284.66% |          1.65 |       0.03x |     -97.05% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  248.79 |  16.91x | 1591.13% |          3.30 |       0.06x |     -94.09% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  495.09 |  33.65x | 3265.27% |          1.66 |       0.03x |     -97.03% |
| ryml_yaml_ievt_resize_inplace_reuse              |  497.90 |  33.84x | 3284.36% |          1.65 |       0.03x |     -97.05% |
| ryml_yaml_ievt_resize_inplace_reserve            |  495.77 |  33.70x | 3269.90% |          1.66 |       0.03x |     -97.03% |
| ryml_yaml_ievt_resize_inplace                    |  249.77 |  16.98x | 1597.78% |          3.29 |       0.06x |     -94.11% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  500.51 |  34.02x | 3302.15% |          1.64 |       0.03x |     -97.06% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  166.54 |  11.32x | 1032.01% |          4.93 |       0.09x |     -91.17% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  500.23 |  34.00x | 3300.20% |          1.64 |       0.03x |     -97.06% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  499.11 |  33.93x | 3292.62% |          1.65 |       0.03x |     -97.05% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  498.23 |  33.87x | 3286.65% |          1.65 |       0.03x |     -97.05% |
| ryml_yaml_ievt_noresize_inplace                  |  250.46 |  17.02x | 1602.46% |          3.28 |       0.06x |     -94.13% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  493.48 |  33.54x | 3254.37% |          1.66 |       0.03x |     -97.02% |
| ryml_yaml_tree_inplace_nofilter                  |  495.66 |  33.69x | 3269.17% |          1.66 |       0.03x |     -97.03% |
| ryml_yaml_tree_inplace_reuse_reserve             |  492.37 |  33.47x | 3246.76% |          1.67 |       0.03x |     -97.01% |
| ryml_yaml_tree_inplace_reuse                     |  491.69 |  33.42x | 3242.20% |          1.67 |       0.03x |     -97.01% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  495.11 |  33.65x | 3265.39% |          1.66 |       0.03x |     -97.03% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  491.74 |  33.43x | 3242.51% |          1.67 |       0.03x |     -97.01% |
| ryml_yaml_tree_inplace_reserve                   |  491.44 |  33.41x | 3240.50% |          1.67 |       0.03x |     -97.01% |
| ryml_yaml_tree_inplace                           |  493.54 |  33.55x | 3254.76% |          1.66 |       0.03x |     -97.02% |
| ryml_yaml_tree_arena_nofilter_reserve            |  427.32 |  29.05x | 2804.65% |          1.92 |       0.03x |     -96.56% |
| ryml_yaml_tree_arena_nofilter                    |  433.30 |  29.45x | 2845.30% |          1.90 |       0.03x |     -96.60% |
| ryml_yaml_tree_arena_reuse_reserve               |  481.12 |  32.70x | 3170.29% |          1.71 |       0.03x |     -96.94% |
| ryml_yaml_tree_arena_reuse                       |  481.14 |  32.70x | 3170.49% |          1.71 |       0.03x |     -96.94% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  480.74 |  32.68x | 3167.71% |          1.71 |       0.03x |     -96.94% |
| ryml_yaml_tree_arena_reuse_nofilter              |  433.16 |  29.44x | 2844.33% |          1.90 |       0.03x |     -96.60% |
| ryml_yaml_tree_arena_reserve                     |  429.30 |  29.18x | 2818.06% |          1.91 |       0.03x |     -96.57% |
| ryml_yaml_tree_arena                             |  433.19 |  29.45x | 2844.56% |          1.90 |       0.03x |     -96.60% |
| libyaml_arena                                    |  102.00 |   6.93x |  593.33% |          8.05 |       0.14x |     -85.58% |
| libyaml_arena_reuse                              |  101.55 |   6.90x |  590.28% |          8.09 |       0.14x |     -85.51% |
| libfyaml_arena                                   |  201.54 |  13.70x | 1269.93% |          4.08 |       0.07x |     -92.70% |
| yamlcpp_arena                                    |   14.71 |   1.00x |    0.00% |         55.85 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

