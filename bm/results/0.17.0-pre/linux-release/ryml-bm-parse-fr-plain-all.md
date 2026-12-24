## parse benchmark: fr-plain

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-fr-plain-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-fr-plain-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: fr-plain

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-fr-plain-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-fr-plain-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-fr-plain: MB/s](./ryml-bm-parse-fr-plain-all-mega_bytes_per_second.png)](./ryml-bm-parse-fr-plain-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-fr-plain: CPU time](./ryml-bm-parse-fr-plain-all-cpu_time_ms.png)](./ryml-bm-parse-fr-plain-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                  parse benchmark: fr-plain                                                  |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  286.79 |  28.39x | 2738.71% |          0.60 |       0.04x |     -96.48% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  148.62 |  14.71x | 1371.11% |          1.15 |       0.07x |     -93.20% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  288.73 |  28.58x | 2757.91% |          0.59 |       0.03x |     -96.50% |
| ryml_yaml_ievt_resize_inplace_reuse              |  288.06 |  28.51x | 2751.31% |          0.59 |       0.04x |     -96.49% |
| ryml_yaml_ievt_resize_inplace_reserve            |  280.53 |  27.77x | 2676.80% |          0.61 |       0.04x |     -96.40% |
| ryml_yaml_ievt_resize_inplace                    |  147.89 |  14.64x | 1363.83% |          1.15 |       0.07x |     -93.17% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  301.98 |  29.89x | 2889.10% |          0.57 |       0.03x |     -96.65% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  101.31 |  10.03x |  902.83% |          1.69 |       0.10x |     -90.03% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  303.77 |  30.07x | 2906.82% |          0.56 |       0.03x |     -96.67% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  302.11 |  29.90x | 2890.33% |          0.57 |       0.03x |     -96.66% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  298.78 |  29.57x | 2857.36% |          0.57 |       0.03x |     -96.62% |
| ryml_yaml_ievt_noresize_inplace                  |  153.14 |  15.16x | 1415.86% |          1.11 |       0.07x |     -93.40% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  285.09 |  28.22x | 2721.88% |          0.60 |       0.04x |     -96.46% |
| ryml_yaml_tree_inplace_nofilter                  |  286.60 |  28.37x | 2736.86% |          0.60 |       0.04x |     -96.47% |
| ryml_yaml_tree_inplace_reuse_reserve             |  285.62 |  28.27x | 2727.15% |          0.60 |       0.04x |     -96.46% |
| ryml_yaml_tree_inplace_reuse                     |  285.51 |  28.26x | 2726.02% |          0.60 |       0.04x |     -96.46% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  285.93 |  28.30x | 2730.24% |          0.60 |       0.04x |     -96.47% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  285.13 |  28.22x | 2722.27% |          0.60 |       0.04x |     -96.46% |
| ryml_yaml_tree_inplace_reserve                   |  286.67 |  28.38x | 2737.57% |          0.60 |       0.04x |     -96.48% |
| ryml_yaml_tree_inplace                           |  285.76 |  28.29x | 2728.54% |          0.60 |       0.04x |     -96.46% |
| ryml_yaml_tree_arena_nofilter_reserve            |  281.19 |  27.83x | 2683.26% |          0.61 |       0.04x |     -96.41% |
| ryml_yaml_tree_arena_nofilter                    |  282.75 |  27.99x | 2698.77% |          0.60 |       0.04x |     -96.43% |
| ryml_yaml_tree_arena_reuse_reserve               |  279.84 |  27.70x | 2669.90% |          0.61 |       0.04x |     -96.39% |
| ryml_yaml_tree_arena_reuse                       |  284.76 |  28.19x | 2718.64% |          0.60 |       0.04x |     -96.45% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  285.19 |  28.23x | 2722.91% |          0.60 |       0.04x |     -96.46% |
| ryml_yaml_tree_arena_reuse_nofilter              |  283.16 |  28.03x | 2702.81% |          0.60 |       0.04x |     -96.43% |
| ryml_yaml_tree_arena_reserve                     |  284.98 |  28.21x | 2720.77% |          0.60 |       0.04x |     -96.45% |
| ryml_yaml_tree_arena                             |  285.58 |  28.27x | 2726.79% |          0.60 |       0.04x |     -96.46% |
| libyaml_arena                                    |   59.28 |   5.87x |  486.74% |          2.88 |       0.17x |     -82.96% |
| libyaml_arena_reuse                              |   65.55 |   6.49x |  548.87% |          2.60 |       0.15x |     -84.59% |
| libfyaml_arena                                   |    1.09 |   0.11x |  -89.24% |        157.06 |       9.29x |     829.34% |
| yamlcpp_arena                                    |   10.10 |   1.00x |    0.00% |         16.90 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

