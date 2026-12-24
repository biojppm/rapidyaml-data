## parse benchmark: colon-dense

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-colon-dense-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-colon-dense-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: colon-dense

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-colon-dense-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-colon-dense-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-colon-dense: MB/s](./ryml-bm-parse-colon-dense-all-mega_bytes_per_second.png)](./ryml-bm-parse-colon-dense-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-colon-dense: CPU time](./ryml-bm-parse-colon-dense-all-cpu_time_ms.png)](./ryml-bm-parse-colon-dense-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                 parse benchmark: colon-dense                                                |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  360.80 |  30.12x | 2912.06% |          8.61 |       0.03x |     -96.68% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  169.99 |  14.19x | 1319.13% |         18.28 |       0.07x |     -92.95% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  347.07 |  28.97x | 2797.43% |          8.95 |       0.03x |     -96.55% |
| ryml_yaml_ievt_resize_inplace_reuse              |  354.56 |  29.60x | 2859.95% |          8.76 |       0.03x |     -96.62% |
| ryml_yaml_ievt_resize_inplace_reserve            |  356.15 |  29.73x | 2873.25% |          8.72 |       0.03x |     -96.64% |
| ryml_yaml_ievt_resize_inplace                    |  182.14 |  15.21x | 1420.59% |         17.06 |       0.07x |     -93.42% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  394.18 |  32.91x | 3190.73% |          7.88 |       0.03x |     -96.96% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  130.31 |  10.88x |  987.85% |         23.84 |       0.09x |     -90.81% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  387.37 |  32.34x | 3133.91% |          8.02 |       0.03x |     -96.91% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  384.41 |  32.09x | 3109.19% |          8.08 |       0.03x |     -96.88% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  393.13 |  32.82x | 3181.97% |          7.90 |       0.03x |     -96.95% |
| ryml_yaml_ievt_noresize_inplace                  |  191.87 |  16.02x | 1501.77% |         16.19 |       0.06x |     -93.76% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  361.05 |  30.14x | 2914.13% |          8.60 |       0.03x |     -96.68% |
| ryml_yaml_tree_inplace_nofilter                  |  365.74 |  30.53x | 2953.30% |          8.49 |       0.03x |     -96.72% |
| ryml_yaml_tree_inplace_reuse_reserve             |  368.36 |  30.75x | 2975.19% |          8.43 |       0.03x |     -96.75% |
| ryml_yaml_tree_inplace_reuse                     |  383.56 |  32.02x | 3102.11% |          8.10 |       0.03x |     -96.88% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  362.83 |  30.29x | 2928.97% |          8.56 |       0.03x |     -96.70% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  364.58 |  30.44x | 2943.59% |          8.52 |       0.03x |     -96.71% |
| ryml_yaml_tree_inplace_reserve                   |  363.39 |  30.34x | 2933.68% |          8.55 |       0.03x |     -96.70% |
| ryml_yaml_tree_inplace                           |  366.17 |  30.57x | 2956.93% |          8.48 |       0.03x |     -96.73% |
| ryml_yaml_tree_arena_nofilter_reserve            |  373.32 |  31.17x | 3016.61% |          8.32 |       0.03x |     -96.79% |
| ryml_yaml_tree_arena_nofilter                    |  371.56 |  31.02x | 3001.88% |          8.36 |       0.03x |     -96.78% |
| ryml_yaml_tree_arena_reuse_reserve               |  368.65 |  30.78x | 2977.60% |          8.43 |       0.03x |     -96.75% |
| ryml_yaml_tree_arena_reuse                       |  373.55 |  31.19x | 3018.54% |          8.32 |       0.03x |     -96.79% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  369.01 |  30.81x | 2980.56% |          8.42 |       0.03x |     -96.75% |
| ryml_yaml_tree_arena_reuse_nofilter              |  366.61 |  30.61x | 2960.53% |          8.47 |       0.03x |     -96.73% |
| ryml_yaml_tree_arena_reserve                     |  333.97 |  27.88x | 2688.10% |          9.30 |       0.04x |     -96.41% |
| ryml_yaml_tree_arena                             |  370.83 |  30.96x | 2995.83% |          8.38 |       0.03x |     -96.77% |
| libyaml_arena                                    |  107.20 |   8.95x |  794.90% |         28.98 |       0.11x |     -88.83% |
| libyaml_arena_reuse                              |   93.72 |   7.82x |  682.42% |         33.15 |       0.13x |     -87.22% |
| libfyaml_arena                                   |  142.66 |  11.91x | 1091.00% |         21.78 |       0.08x |     -91.60% |
| yamlcpp_arena                                    |   11.98 |   1.00x |    0.00% |        259.35 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

