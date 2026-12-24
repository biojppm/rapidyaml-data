## parse benchmark: style_maps_blck_outer1000_inner10

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-style_maps_blck_outer1000_inner10-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-style_maps_blck_outer1000_inner10-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: style_maps_blck_outer1000_inner10

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-style_maps_blck_outer1000_inner10-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-style_maps_blck_outer1000_inner10-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_maps_blck_outer1000_inner10: MB/s](./ryml-bm-parse-style_maps_blck_outer1000_inner10-all-mega_bytes_per_second.png)](./ryml-bm-parse-style_maps_blck_outer1000_inner10-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_maps_blck_outer1000_inner10: CPU time](./ryml-bm-parse-style_maps_blck_outer1000_inner10-all-cpu_time_ms.png)](./ryml-bm-parse-style_maps_blck_outer1000_inner10-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                      parse benchmark: style_maps_blck_outer1000_inner10                                     |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  122.40 |  28.48x | 2748.31% |          0.73 |       0.04x |     -96.49% |
| ryml_yaml_ievt_resize_inplace_nofilter           |   66.54 |  15.48x | 1448.32% |          1.34 |       0.06x |     -93.54% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  122.50 |  28.51x | 2750.54% |          0.73 |       0.04x |     -96.49% |
| ryml_yaml_ievt_resize_inplace_reuse              |  122.80 |  28.57x | 2757.49% |          0.72 |       0.03x |     -96.50% |
| ryml_yaml_ievt_resize_inplace_reserve            |  122.93 |  28.60x | 2760.48% |          0.72 |       0.03x |     -96.50% |
| ryml_yaml_ievt_resize_inplace                    |   66.52 |  15.48x | 1447.88% |          1.34 |       0.06x |     -93.54% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  133.91 |  31.16x | 3016.03% |          0.66 |       0.03x |     -96.79% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |   45.09 |  10.49x |  949.26% |          1.97 |       0.10x |     -90.47% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  134.17 |  31.22x | 3022.00% |          0.66 |       0.03x |     -96.80% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  133.84 |  31.14x | 3014.37% |          0.66 |       0.03x |     -96.79% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  134.10 |  31.21x | 3020.50% |          0.66 |       0.03x |     -96.80% |
| ryml_yaml_ievt_noresize_inplace                  |   68.27 |  15.89x | 1488.62% |          1.30 |       0.06x |     -93.71% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  119.65 |  27.84x | 2684.32% |          0.74 |       0.04x |     -96.41% |
| ryml_yaml_tree_inplace_nofilter                  |  101.04 |  23.51x | 2251.20% |          0.88 |       0.04x |     -95.75% |
| ryml_yaml_tree_inplace_reuse_reserve             |  119.35 |  27.77x | 2677.20% |          0.74 |       0.04x |     -96.40% |
| ryml_yaml_tree_inplace_reuse                     |  119.36 |  27.78x | 2677.53% |          0.74 |       0.04x |     -96.40% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  119.22 |  27.74x | 2674.29% |          0.75 |       0.04x |     -96.40% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  119.10 |  27.71x | 2671.33% |          0.75 |       0.04x |     -96.39% |
| ryml_yaml_tree_inplace_reserve                   |  119.76 |  27.87x | 2686.83% |          0.74 |       0.04x |     -96.41% |
| ryml_yaml_tree_inplace                           |  100.58 |  23.40x | 2240.40% |          0.88 |       0.04x |     -95.73% |
| ryml_yaml_tree_arena_nofilter_reserve            |  118.87 |  27.66x | 2665.98% |          0.75 |       0.04x |     -96.38% |
| ryml_yaml_tree_arena_nofilter                    |  100.08 |  23.29x | 2228.79% |          0.89 |       0.04x |     -95.71% |
| ryml_yaml_tree_arena_reuse_reserve               |  118.86 |  27.66x | 2665.83% |          0.75 |       0.04x |     -96.38% |
| ryml_yaml_tree_arena_reuse                       |  119.00 |  27.69x | 2669.06% |          0.75 |       0.04x |     -96.39% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  118.34 |  27.54x | 2653.84% |          0.75 |       0.04x |     -96.37% |
| ryml_yaml_tree_arena_reuse_nofilter              |   52.06 |  12.11x | 1111.37% |          1.71 |       0.08x |     -91.74% |
| ryml_yaml_tree_arena_reserve                     |  118.96 |  27.68x | 2668.24% |          0.75 |       0.04x |     -96.39% |
| ryml_yaml_tree_arena                             |   52.92 |  12.32x | 1131.51% |          1.68 |       0.08x |     -91.88% |
| libyaml_arena                                    |   26.33 |   6.13x |  512.72% |          3.38 |       0.16x |     -83.68% |
| libyaml_arena_reuse                              |   36.68 |   8.54x |  753.55% |          2.42 |       0.12x |     -88.28% |
| libfyaml_arena                                   |   13.07 |   3.04x |  204.18% |          6.80 |       0.33x |     -67.12% |
| yamlcpp_arena                                    |    4.30 |   1.00x |    0.00% |         20.69 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

