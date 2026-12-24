## parse benchmark: dquo-regex

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-dquo-regex-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-dquo-regex-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: dquo-regex

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-dquo-regex-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-dquo-regex-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dquo-regex: MB/s](./ryml-bm-parse-dquo-regex-all-mega_bytes_per_second.png)](./ryml-bm-parse-dquo-regex-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dquo-regex: CPU time](./ryml-bm-parse-dquo-regex-all-cpu_time_ms.png)](./ryml-bm-parse-dquo-regex-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                 parse benchmark: dquo-regex                                                 |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  444.73 |  33.60x | 3259.68% |          0.63 |       0.03x |     -97.02% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  237.29 |  17.93x | 1692.55% |          1.19 |       0.06x |     -94.42% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  445.55 |  33.66x | 3265.83% |          0.63 |       0.03x |     -97.03% |
| ryml_yaml_ievt_resize_inplace_reuse              |  233.73 |  17.66x | 1665.69% |          1.21 |       0.06x |     -94.34% |
| ryml_yaml_ievt_resize_inplace_reserve            |  233.13 |  17.61x | 1661.18% |          1.21 |       0.06x |     -94.32% |
| ryml_yaml_ievt_resize_inplace                    |  120.89 |   9.13x |  813.24% |          2.33 |       0.11x |     -89.05% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  476.24 |  35.98x | 3497.68% |          0.59 |       0.03x |     -97.22% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  160.43 |  12.12x | 1111.96% |          1.76 |       0.08x |     -91.75% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  475.81 |  35.94x | 3494.42% |          0.59 |       0.03x |     -97.22% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  231.47 |  17.49x | 1648.63% |          1.22 |       0.06x |     -94.28% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  230.98 |  17.45x | 1644.91% |          1.22 |       0.06x |     -94.27% |
| ryml_yaml_ievt_noresize_inplace                  |  115.22 |   8.70x |  770.43% |          2.45 |       0.11x |     -88.51% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  414.08 |  31.28x | 3028.15% |          0.68 |       0.03x |     -96.80% |
| ryml_yaml_tree_inplace_nofilter                  |  415.79 |  31.41x | 3041.05% |          0.68 |       0.03x |     -96.82% |
| ryml_yaml_tree_inplace_reuse_reserve             |  232.82 |  17.59x | 1658.78% |          1.21 |       0.06x |     -94.31% |
| ryml_yaml_tree_inplace_reuse                     |  233.21 |  17.62x | 1661.75% |          1.21 |       0.06x |     -94.32% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  426.39 |  32.21x | 3121.13% |          0.66 |       0.03x |     -96.90% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  426.42 |  32.21x | 3121.36% |          0.66 |       0.03x |     -96.90% |
| ryml_yaml_tree_inplace_reserve                   |  235.52 |  17.79x | 1679.21% |          1.20 |       0.06x |     -94.38% |
| ryml_yaml_tree_inplace                           |  234.21 |  17.69x | 1669.31% |          1.20 |       0.06x |     -94.35% |
| ryml_yaml_tree_arena_nofilter_reserve            |  406.85 |  30.73x | 2973.47% |          0.69 |       0.03x |     -96.75% |
| ryml_yaml_tree_arena_nofilter                    |  418.78 |  31.64x | 3063.60% |          0.67 |       0.03x |     -96.84% |
| ryml_yaml_tree_arena_reuse_reserve               |  231.04 |  17.45x | 1645.37% |          1.22 |       0.06x |     -94.27% |
| ryml_yaml_tree_arena_reuse                       |  233.23 |  17.62x | 1661.92% |          1.21 |       0.06x |     -94.32% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  407.75 |  30.80x | 2980.30% |          0.69 |       0.03x |     -96.75% |
| ryml_yaml_tree_arena_reuse_nofilter              |  415.28 |  31.37x | 3037.17% |          0.68 |       0.03x |     -96.81% |
| ryml_yaml_tree_arena_reserve                     |  230.82 |  17.44x | 1643.73% |          1.22 |       0.06x |     -94.27% |
| ryml_yaml_tree_arena                             |  230.20 |  17.39x | 1639.00% |          1.22 |       0.06x |     -94.25% |
| libyaml_arena                                    |   79.34 |   5.99x |  499.39% |          3.55 |       0.17x |     -83.32% |
| libyaml_arena_reuse                              |   80.55 |   6.09x |  508.50% |          3.50 |       0.16x |     -83.57% |
| libfyaml_arena                                   |    0.40 |   0.03x |  -97.01% |        711.79 |      33.43x |    3242.51% |
| yamlcpp_arena                                    |   13.24 |   1.00x |    0.00% |         21.30 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

