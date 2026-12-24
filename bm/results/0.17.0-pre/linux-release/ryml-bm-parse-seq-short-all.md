## parse benchmark: seq-short

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-seq-short-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-seq-short-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: seq-short

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-seq-short-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-seq-short-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-short: MB/s](./ryml-bm-parse-seq-short-all-mega_bytes_per_second.png)](./ryml-bm-parse-seq-short-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-short: CPU time](./ryml-bm-parse-seq-short-all-cpu_time_ms.png)](./ryml-bm-parse-seq-short-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                  parse benchmark: seq-short                                                 |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  239.87 |  27.69x | 2668.52% |          3.75 |       0.04x |     -96.39% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  123.79 |  14.29x | 1328.71% |          7.26 |       0.07x |     -93.00% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  240.00 |  27.70x | 2670.04% |          3.75 |       0.04x |     -96.39% |
| ryml_yaml_ievt_resize_inplace_reuse              |  240.41 |  27.75x | 2674.77% |          3.74 |       0.04x |     -96.40% |
| ryml_yaml_ievt_resize_inplace_reserve            |  240.10 |  27.71x | 2671.11% |          3.74 |       0.04x |     -96.39% |
| ryml_yaml_ievt_resize_inplace                    |  124.31 |  14.35x | 1334.69% |          7.23 |       0.07x |     -93.03% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  245.84 |  28.37x | 2737.36% |          3.66 |       0.04x |     -96.48% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |   82.50 |   9.52x |  852.15% |         10.90 |       0.11x |     -89.50% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  245.79 |  28.37x | 2736.80% |          3.66 |       0.04x |     -96.47% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  247.40 |  28.55x | 2755.41% |          3.63 |       0.04x |     -96.50% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  246.52 |  28.45x | 2745.29% |          3.65 |       0.04x |     -96.49% |
| ryml_yaml_ievt_noresize_inplace                  |  123.86 |  14.30x | 1329.55% |          7.26 |       0.07x |     -93.00% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  227.55 |  26.26x | 2526.27% |          3.95 |       0.04x |     -96.19% |
| ryml_yaml_tree_inplace_nofilter                  |  227.86 |  26.30x | 2529.93% |          3.95 |       0.04x |     -96.20% |
| ryml_yaml_tree_inplace_reuse_reserve             |  227.95 |  26.31x | 2530.91% |          3.94 |       0.04x |     -96.20% |
| ryml_yaml_tree_inplace_reuse                     |  228.09 |  26.33x | 2532.52% |          3.94 |       0.04x |     -96.20% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  227.56 |  26.26x | 2526.45% |          3.95 |       0.04x |     -96.19% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  228.37 |  26.36x | 2535.74% |          3.94 |       0.04x |     -96.21% |
| ryml_yaml_tree_inplace_reserve                   |  228.25 |  26.34x | 2534.35% |          3.94 |       0.04x |     -96.20% |
| ryml_yaml_tree_inplace                           |  228.16 |  26.33x | 2533.38% |          3.94 |       0.04x |     -96.20% |
| ryml_yaml_tree_arena_nofilter_reserve            |  224.44 |  25.90x | 2490.37% |          4.01 |       0.04x |     -96.14% |
| ryml_yaml_tree_arena_nofilter                    |  225.24 |  26.00x | 2499.68% |          3.99 |       0.04x |     -96.15% |
| ryml_yaml_tree_arena_reuse_reserve               |  224.90 |  25.96x | 2495.67% |          4.00 |       0.04x |     -96.15% |
| ryml_yaml_tree_arena_reuse                       |  224.81 |  25.95x | 2494.70% |          4.00 |       0.04x |     -96.15% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  223.28 |  25.77x | 2476.99% |          4.03 |       0.04x |     -96.12% |
| ryml_yaml_tree_arena_reuse_nofilter              |  224.08 |  25.86x | 2486.25% |          4.01 |       0.04x |     -96.13% |
| ryml_yaml_tree_arena_reserve                     |  224.26 |  25.88x | 2488.34% |          4.01 |       0.04x |     -96.14% |
| ryml_yaml_tree_arena                             |  224.13 |  25.87x | 2486.86% |          4.01 |       0.04x |     -96.13% |
| libyaml_arena                                    |   53.57 |   6.18x |  518.23% |         16.78 |       0.16x |     -83.82% |
| libyaml_arena_reuse                              |   55.86 |   6.45x |  544.71% |         16.10 |       0.16x |     -84.49% |
| libfyaml_arena                                   |   60.88 |   7.03x |  602.65% |         14.77 |       0.14x |     -85.77% |
| yamlcpp_arena                                    |    8.66 |   1.00x |    0.00% |        103.77 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

