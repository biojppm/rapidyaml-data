## parse benchmark: seq-mid

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-seq-mid-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-seq-mid-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: seq-mid

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-seq-mid-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-seq-mid-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-mid: MB/s](./ryml-bm-parse-seq-mid-all-mega_bytes_per_second.png)](./ryml-bm-parse-seq-mid-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-mid: CPU time](./ryml-bm-parse-seq-mid-all-cpu_time_ms.png)](./ryml-bm-parse-seq-mid-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                   parse benchmark: seq-mid                                                  |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  314.92 |  28.08x | 2708.06% |          3.24 |       0.04x |     -96.44% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  161.24 |  14.38x | 1337.69% |          6.32 |       0.07x |     -93.04% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  315.94 |  28.17x | 2717.16% |          3.23 |       0.04x |     -96.45% |
| ryml_yaml_ievt_resize_inplace_reuse              |  318.47 |  28.40x | 2739.73% |          3.20 |       0.04x |     -96.48% |
| ryml_yaml_ievt_resize_inplace_reserve            |  316.20 |  28.19x | 2719.49% |          3.22 |       0.04x |     -96.45% |
| ryml_yaml_ievt_resize_inplace                    |  161.91 |  14.44x | 1343.69% |          6.30 |       0.07x |     -93.07% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  326.72 |  29.13x | 2813.24% |          3.12 |       0.03x |     -96.57% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  109.21 |   9.74x |  873.77% |          9.33 |       0.10x |     -89.73% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  326.93 |  29.15x | 2815.14% |          3.12 |       0.03x |     -96.57% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  327.83 |  29.23x | 2823.18% |          3.11 |       0.03x |     -96.58% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  327.17 |  29.17x | 2817.29% |          3.12 |       0.03x |     -96.57% |
| ryml_yaml_ievt_noresize_inplace                  |  164.03 |  14.63x | 1362.63% |          6.21 |       0.07x |     -93.16% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  310.28 |  27.67x | 2666.65% |          3.29 |       0.04x |     -96.39% |
| ryml_yaml_tree_inplace_nofilter                  |  310.99 |  27.73x | 2673.03% |          3.28 |       0.04x |     -96.39% |
| ryml_yaml_tree_inplace_reuse_reserve             |  310.96 |  27.73x | 2672.79% |          3.28 |       0.04x |     -96.39% |
| ryml_yaml_tree_inplace_reuse                     |  310.82 |  27.72x | 2671.51% |          3.28 |       0.04x |     -96.39% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  310.95 |  27.73x | 2672.66% |          3.28 |       0.04x |     -96.39% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  310.55 |  27.69x | 2669.09% |          3.28 |       0.04x |     -96.39% |
| ryml_yaml_tree_inplace_reserve                   |  311.32 |  27.76x | 2675.94% |          3.27 |       0.04x |     -96.40% |
| ryml_yaml_tree_inplace                           |  310.16 |  27.66x | 2665.65% |          3.29 |       0.04x |     -96.38% |
| ryml_yaml_tree_arena_nofilter_reserve            |  304.58 |  27.16x | 2615.85% |          3.35 |       0.04x |     -96.32% |
| ryml_yaml_tree_arena_nofilter                    |  303.85 |  27.09x | 2609.34% |          3.35 |       0.04x |     -96.31% |
| ryml_yaml_tree_arena_reuse_reserve               |  304.61 |  27.16x | 2616.16% |          3.35 |       0.04x |     -96.32% |
| ryml_yaml_tree_arena_reuse                       |  304.31 |  27.13x | 2613.43% |          3.35 |       0.04x |     -96.31% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  304.64 |  27.16x | 2616.37% |          3.35 |       0.04x |     -96.32% |
| ryml_yaml_tree_arena_reuse_nofilter              |  303.87 |  27.10x | 2609.55% |          3.35 |       0.04x |     -96.31% |
| ryml_yaml_tree_arena_reserve                     |  304.66 |  27.17x | 2616.53% |          3.35 |       0.04x |     -96.32% |
| ryml_yaml_tree_arena                             |  304.70 |  27.17x | 2616.97% |          3.35 |       0.04x |     -96.32% |
| libyaml_arena                                    |   69.48 |   6.20x |  519.51% |         14.67 |       0.16x |     -83.86% |
| libyaml_arena_reuse                              |   70.35 |   6.27x |  527.27% |         14.49 |       0.16x |     -84.06% |
| libfyaml_arena                                   |  102.23 |   9.12x |  811.55% |          9.97 |       0.11x |     -89.03% |
| yamlcpp_arena                                    |   11.21 |   1.00x |    0.00% |         90.89 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

