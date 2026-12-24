## parse benchmark: hash-early

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-hash-early-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-hash-early-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: hash-early

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-hash-early-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-hash-early-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-hash-early: MB/s](./ryml-bm-parse-hash-early-all-mega_bytes_per_second.png)](./ryml-bm-parse-hash-early-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-hash-early: CPU time](./ryml-bm-parse-hash-early-all-cpu_time_ms.png)](./ryml-bm-parse-hash-early-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                 parse benchmark: hash-early                                                 |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  295.31 |  29.55x | 2855.10% |          2.03 |       0.03x |     -96.62% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  152.02 |  15.21x | 1421.28% |          3.94 |       0.07x |     -93.43% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  295.00 |  29.52x | 2852.03% |          2.03 |       0.03x |     -96.61% |
| ryml_yaml_ievt_resize_inplace_reuse              |  296.36 |  29.66x | 2865.66% |          2.02 |       0.03x |     -96.63% |
| ryml_yaml_ievt_resize_inplace_reserve            |  294.71 |  29.49x | 2849.14% |          2.03 |       0.03x |     -96.61% |
| ryml_yaml_ievt_resize_inplace                    |  153.36 |  15.35x | 1434.64% |          3.91 |       0.07x |     -93.48% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  310.15 |  31.04x | 3003.60% |          1.93 |       0.03x |     -96.78% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  103.07 |  10.31x |  931.44% |          5.81 |       0.10x |     -90.30% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  309.43 |  30.96x | 2996.39% |          1.94 |       0.03x |     -96.77% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  309.13 |  30.93x | 2993.44% |          1.94 |       0.03x |     -96.77% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  308.69 |  30.89x | 2989.08% |          1.94 |       0.03x |     -96.76% |
| ryml_yaml_ievt_noresize_inplace                  |  155.69 |  15.58x | 1457.96% |          3.85 |       0.06x |     -93.58% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  295.57 |  29.58x | 2857.72% |          2.03 |       0.03x |     -96.62% |
| ryml_yaml_tree_inplace_nofilter                  |  296.99 |  29.72x | 2871.93% |          2.02 |       0.03x |     -96.64% |
| ryml_yaml_tree_inplace_reuse_reserve             |  296.53 |  29.67x | 2867.37% |          2.02 |       0.03x |     -96.63% |
| ryml_yaml_tree_inplace_reuse                     |  294.91 |  29.51x | 2851.15% |          2.03 |       0.03x |     -96.61% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  296.01 |  29.62x | 2862.12% |          2.02 |       0.03x |     -96.62% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  295.04 |  29.52x | 2852.39% |          2.03 |       0.03x |     -96.61% |
| ryml_yaml_tree_inplace_reserve                   |  296.46 |  29.67x | 2866.68% |          2.02 |       0.03x |     -96.63% |
| ryml_yaml_tree_inplace                           |  295.31 |  29.55x | 2855.13% |          2.03 |       0.03x |     -96.62% |
| ryml_yaml_tree_arena_nofilter_reserve            |  290.27 |  29.05x | 2804.68% |          2.06 |       0.03x |     -96.56% |
| ryml_yaml_tree_arena_nofilter                    |  290.96 |  29.12x | 2811.58% |          2.06 |       0.03x |     -96.57% |
| ryml_yaml_tree_arena_reuse_reserve               |  291.16 |  29.14x | 2813.61% |          2.06 |       0.03x |     -96.57% |
| ryml_yaml_tree_arena_reuse                       |  289.49 |  28.97x | 2796.86% |          2.07 |       0.03x |     -96.55% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  291.40 |  29.16x | 2816.03% |          2.06 |       0.03x |     -96.57% |
| ryml_yaml_tree_arena_reuse_nofilter              |  290.57 |  29.08x | 2807.66% |          2.06 |       0.03x |     -96.56% |
| ryml_yaml_tree_arena_reserve                     |  291.86 |  29.21x | 2820.56% |          2.05 |       0.03x |     -96.58% |
| ryml_yaml_tree_arena                             |  290.82 |  29.10x | 2810.17% |          2.06 |       0.03x |     -96.56% |
| libyaml_arena                                    |   67.15 |   6.72x |  572.00% |          8.92 |       0.15x |     -85.12% |
| libyaml_arena_reuse                              |   73.80 |   7.39x |  638.51% |          8.12 |       0.14x |     -86.46% |
| libfyaml_arena                                   |    0.32 |   0.03x |  -96.80% |       1871.91 |      31.23x |    3022.51% |
| yamlcpp_arena                                    |    9.99 |   1.00x |    0.00% |         59.95 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

