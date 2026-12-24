## parse benchmark: style_maps_blck_outer1000_inner100

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-style_maps_blck_outer1000_inner100-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-style_maps_blck_outer1000_inner100-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: style_maps_blck_outer1000_inner100

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-style_maps_blck_outer1000_inner100-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-style_maps_blck_outer1000_inner100-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_maps_blck_outer1000_inner100: MB/s](./ryml-bm-parse-style_maps_blck_outer1000_inner100-all-mega_bytes_per_second.png)](./ryml-bm-parse-style_maps_blck_outer1000_inner100-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_maps_blck_outer1000_inner100: CPU time](./ryml-bm-parse-style_maps_blck_outer1000_inner100-all-cpu_time_ms.png)](./ryml-bm-parse-style_maps_blck_outer1000_inner100-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                     parse benchmark: style_maps_blck_outer1000_inner100                                     |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  134.52 |  30.21x | 2920.73% |          7.28 |       0.03x |     -96.69% |
| ryml_yaml_ievt_resize_inplace_nofilter           |   73.15 |  16.43x | 1542.66% |         13.38 |       0.06x |     -93.91% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  140.55 |  31.56x | 3056.17% |          6.97 |       0.03x |     -96.83% |
| ryml_yaml_ievt_resize_inplace_reuse              |  138.63 |  31.13x | 3013.08% |          7.06 |       0.03x |     -96.79% |
| ryml_yaml_ievt_resize_inplace_reserve            |  135.83 |  30.50x | 2950.06% |          7.21 |       0.03x |     -96.72% |
| ryml_yaml_ievt_resize_inplace                    |   73.39 |  16.48x | 1548.06% |         13.34 |       0.06x |     -93.93% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  152.86 |  34.33x | 3332.55% |          6.40 |       0.03x |     -97.09% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |   51.79 |  11.63x | 1063.02% |         18.90 |       0.09x |     -91.40% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  152.49 |  34.24x | 3324.26% |          6.42 |       0.03x |     -97.08% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  152.84 |  34.32x | 3332.12% |          6.41 |       0.03x |     -97.09% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  152.15 |  34.17x | 3316.68% |          6.43 |       0.03x |     -97.07% |
| ryml_yaml_ievt_noresize_inplace                  |   77.55 |  17.41x | 1641.35% |         12.62 |       0.06x |     -94.26% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  135.94 |  30.52x | 2952.49% |          7.20 |       0.03x |     -96.72% |
| ryml_yaml_tree_inplace_nofilter                  |  135.64 |  30.46x | 2945.89% |          7.22 |       0.03x |     -96.72% |
| ryml_yaml_tree_inplace_reuse_reserve             |  136.26 |  30.60x | 2959.82% |          7.18 |       0.03x |     -96.73% |
| ryml_yaml_tree_inplace_reuse                     |  135.82 |  30.50x | 2949.80% |          7.21 |       0.03x |     -96.72% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  133.07 |  29.88x | 2888.21% |          7.36 |       0.03x |     -96.65% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  135.05 |  30.33x | 2932.51% |          7.25 |       0.03x |     -96.70% |
| ryml_yaml_tree_inplace_reserve                   |  135.80 |  30.49x | 2949.42% |          7.21 |       0.03x |     -96.72% |
| ryml_yaml_tree_inplace                           |  135.65 |  30.46x | 2946.09% |          7.22 |       0.03x |     -96.72% |
| ryml_yaml_tree_arena_nofilter_reserve            |  134.42 |  30.18x | 2918.46% |          7.28 |       0.03x |     -96.69% |
| ryml_yaml_tree_arena_nofilter                    |  134.04 |  30.10x | 2909.98% |          7.30 |       0.03x |     -96.68% |
| ryml_yaml_tree_arena_reuse_reserve               |  134.41 |  30.18x | 2918.32% |          7.28 |       0.03x |     -96.69% |
| ryml_yaml_tree_arena_reuse                       |  134.52 |  30.21x | 2920.61% |          7.28 |       0.03x |     -96.69% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  133.72 |  30.03x | 2902.71% |          7.32 |       0.03x |     -96.67% |
| ryml_yaml_tree_arena_reuse_nofilter              |  133.82 |  30.05x | 2905.02% |          7.32 |       0.03x |     -96.67% |
| ryml_yaml_tree_arena_reserve                     |  134.22 |  30.14x | 2913.97% |          7.29 |       0.03x |     -96.68% |
| ryml_yaml_tree_arena                             |  134.27 |  30.15x | 2915.12% |          7.29 |       0.03x |     -96.68% |
| libyaml_arena                                    |   37.91 |   8.51x |  751.27% |         25.82 |       0.12x |     -88.25% |
| libyaml_arena_reuse                              |   41.13 |   9.24x |  823.59% |         23.80 |       0.11x |     -89.17% |
| libfyaml_arena                                   |    4.88 |   1.09x |    9.47% |        200.82 |       0.91x |      -8.65% |
| yamlcpp_arena                                    |    4.45 |   1.00x |    0.00% |        219.84 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

