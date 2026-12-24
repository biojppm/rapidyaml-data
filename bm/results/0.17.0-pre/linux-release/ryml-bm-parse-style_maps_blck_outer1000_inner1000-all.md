## parse benchmark: style_maps_blck_outer1000_inner1000

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-style_maps_blck_outer1000_inner1000-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-style_maps_blck_outer1000_inner1000-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: style_maps_blck_outer1000_inner1000

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-style_maps_blck_outer1000_inner1000-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-style_maps_blck_outer1000_inner1000-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_maps_blck_outer1000_inner1000: MB/s](./ryml-bm-parse-style_maps_blck_outer1000_inner1000-all-mega_bytes_per_second.png)](./ryml-bm-parse-style_maps_blck_outer1000_inner1000-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_maps_blck_outer1000_inner1000: CPU time](./ryml-bm-parse-style_maps_blck_outer1000_inner1000-all-cpu_time_ms.png)](./ryml-bm-parse-style_maps_blck_outer1000_inner1000-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                     parse benchmark: style_maps_blck_outer1000_inner1000                                    |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  144.00 |  31.82x | 3081.81% |         74.86 |       0.03x |     -96.86% |
| ryml_yaml_ievt_resize_inplace_nofilter           |   76.32 |  16.86x | 1586.25% |        141.26 |       0.06x |     -94.07% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  143.70 |  31.75x | 3075.14% |         75.02 |       0.03x |     -96.85% |
| ryml_yaml_ievt_resize_inplace_reuse              |  143.48 |  31.70x | 3070.39% |         75.13 |       0.03x |     -96.85% |
| ryml_yaml_ievt_resize_inplace_reserve            |  130.51 |  28.84x | 2783.77% |         82.60 |       0.03x |     -96.53% |
| ryml_yaml_ievt_resize_inplace                    |   68.02 |  15.03x | 1403.05% |        158.47 |       0.07x |     -93.35% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  163.93 |  36.22x | 3522.09% |         65.76 |       0.03x |     -97.24% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |   59.05 |  13.05x | 1204.70% |        182.56 |       0.08x |     -92.34% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  163.60 |  36.15x | 3514.86% |         65.89 |       0.03x |     -97.23% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  164.33 |  36.31x | 3531.00% |         65.60 |       0.03x |     -97.25% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  163.53 |  36.13x | 3513.24% |         65.92 |       0.03x |     -97.23% |
| ryml_yaml_ievt_noresize_inplace                  |   82.83 |  18.30x | 1730.15% |        130.15 |       0.05x |     -94.54% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  133.55 |  29.51x | 2850.92% |         80.72 |       0.03x |     -96.61% |
| ryml_yaml_tree_inplace_nofilter                  |   99.51 |  21.99x | 2098.67% |        108.33 |       0.05x |     -95.45% |
| ryml_yaml_tree_inplace_reuse_reserve             |  142.88 |  31.57x | 3057.08% |         75.45 |       0.03x |     -96.83% |
| ryml_yaml_tree_inplace_reuse                     |  144.87 |  32.01x | 3101.06% |         74.41 |       0.03x |     -96.88% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  143.92 |  31.80x | 3079.93% |         74.90 |       0.03x |     -96.86% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  144.79 |  31.99x | 3099.27% |         74.45 |       0.03x |     -96.87% |
| ryml_yaml_tree_inplace_reserve                   |  134.29 |  29.67x | 2867.27% |         80.27 |       0.03x |     -96.63% |
| ryml_yaml_tree_inplace                           |   99.28 |  21.94x | 2093.63% |        108.58 |       0.05x |     -95.44% |
| ryml_yaml_tree_arena_nofilter_reserve            |  132.29 |  29.23x | 2822.98% |         81.49 |       0.03x |     -96.58% |
| ryml_yaml_tree_arena_nofilter                    |   98.37 |  21.74x | 2073.52% |        109.59 |       0.05x |     -95.40% |
| ryml_yaml_tree_arena_reuse_reserve               |  139.81 |  30.89x | 2989.14% |         77.11 |       0.03x |     -96.76% |
| ryml_yaml_tree_arena_reuse                       |  142.68 |  31.53x | 3052.72% |         75.55 |       0.03x |     -96.83% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  142.25 |  31.43x | 3043.03% |         75.78 |       0.03x |     -96.82% |
| ryml_yaml_tree_arena_reuse_nofilter              |   98.55 |  21.78x | 2077.54% |        109.39 |       0.05x |     -95.41% |
| ryml_yaml_tree_arena_reserve                     |  132.32 |  29.24x | 2823.64% |         81.47 |       0.03x |     -96.58% |
| ryml_yaml_tree_arena                             |   98.30 |  21.72x | 2072.10% |        109.66 |       0.05x |     -95.40% |
| libyaml_arena                                    |   32.40 |   7.16x |  615.93% |        332.70 |       0.14x |     -86.03% |
| libyaml_arena_reuse                              |   44.05 |   9.73x |  873.33% |        244.72 |       0.10x |     -89.73% |
| libfyaml_arena                                   |    0.75 |   0.16x |  -83.50% |      14440.12 |       6.06x |     506.24% |
| yamlcpp_arena                                    |    4.53 |   1.00x |    0.00% |       2381.92 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

