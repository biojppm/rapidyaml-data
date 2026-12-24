## parse benchmark: url32

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-url32-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-url32-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: url32

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-url32-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-url32-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-url32: MB/s](./ryml-bm-parse-url32-all-mega_bytes_per_second.png)](./ryml-bm-parse-url32-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-url32: CPU time](./ryml-bm-parse-url32-all-cpu_time_ms.png)](./ryml-bm-parse-url32-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                    parse benchmark: url32                                                   |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  260.84 |  30.14x | 2914.49% |          1.68 |       0.03x |     -96.68% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  132.62 |  15.33x | 1432.62% |          3.31 |       0.07x |     -93.48% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  261.71 |  30.24x | 2924.47% |          1.68 |       0.03x |     -96.69% |
| ryml_yaml_ievt_resize_inplace_reuse              |  261.81 |  30.26x | 2925.71% |          1.68 |       0.03x |     -96.69% |
| ryml_yaml_ievt_resize_inplace_reserve            |  260.24 |  30.07x | 2907.49% |          1.69 |       0.03x |     -96.67% |
| ryml_yaml_ievt_resize_inplace                    |  135.61 |  15.67x | 1467.21% |          3.24 |       0.06x |     -93.62% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  273.24 |  31.58x | 3057.79% |          1.61 |       0.03x |     -96.83% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |   87.10 |  10.07x |  906.63% |          5.04 |       0.10x |     -90.07% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  272.48 |  31.49x | 3048.99% |          1.61 |       0.03x |     -96.82% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  272.19 |  31.46x | 3045.62% |          1.61 |       0.03x |     -96.82% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  268.73 |  31.06x | 3005.59% |          1.63 |       0.03x |     -96.78% |
| ryml_yaml_ievt_noresize_inplace                  |  137.05 |  15.84x | 1483.83% |          3.20 |       0.06x |     -93.69% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  261.87 |  30.26x | 2926.36% |          1.68 |       0.03x |     -96.70% |
| ryml_yaml_tree_inplace_nofilter                  |  261.63 |  30.24x | 2923.62% |          1.68 |       0.03x |     -96.69% |
| ryml_yaml_tree_inplace_reuse_reserve             |  262.00 |  30.28x | 2927.84% |          1.68 |       0.03x |     -96.70% |
| ryml_yaml_tree_inplace_reuse                     |  261.66 |  30.24x | 2923.92% |          1.68 |       0.03x |     -96.69% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  261.69 |  30.24x | 2924.23% |          1.68 |       0.03x |     -96.69% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  259.20 |  29.95x | 2895.49% |          1.69 |       0.03x |     -96.66% |
| ryml_yaml_tree_inplace_reserve                   |  261.63 |  30.24x | 2923.56% |          1.68 |       0.03x |     -96.69% |
| ryml_yaml_tree_inplace                           |  260.53 |  30.11x | 2910.93% |          1.69 |       0.03x |     -96.68% |
| ryml_yaml_tree_arena_nofilter_reserve            |  257.37 |  29.74x | 2874.36% |          1.71 |       0.03x |     -96.64% |
| ryml_yaml_tree_arena_nofilter                    |  257.05 |  29.71x | 2870.69% |          1.71 |       0.03x |     -96.63% |
| ryml_yaml_tree_arena_reuse_reserve               |  256.53 |  29.65x | 2864.64% |          1.71 |       0.03x |     -96.63% |
| ryml_yaml_tree_arena_reuse                       |  257.98 |  29.81x | 2881.37% |          1.70 |       0.03x |     -96.65% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  257.86 |  29.80x | 2879.98% |          1.70 |       0.03x |     -96.64% |
| ryml_yaml_tree_arena_reuse_nofilter              |  256.98 |  29.70x | 2869.88% |          1.71 |       0.03x |     -96.63% |
| ryml_yaml_tree_arena_reserve                     |  257.17 |  29.72x | 2872.03% |          1.71 |       0.03x |     -96.64% |
| ryml_yaml_tree_arena                             |  257.71 |  29.78x | 2878.30% |          1.70 |       0.03x |     -96.64% |
| libyaml_arena                                    |   75.42 |   8.72x |  771.63% |          5.82 |       0.11x |     -88.53% |
| libyaml_arena_reuse                              |   77.31 |   8.93x |  793.41% |          5.68 |       0.11x |     -88.81% |
| libfyaml_arena                                   |    0.23 |   0.03x |  -97.36% |       1924.03 |      37.92x |    3691.87% |
| yamlcpp_arena                                    |    8.65 |   1.00x |    0.00% |         50.74 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

