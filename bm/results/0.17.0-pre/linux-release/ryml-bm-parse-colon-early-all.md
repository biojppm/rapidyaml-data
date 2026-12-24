## parse benchmark: colon-early

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-colon-early-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-colon-early-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: colon-early

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-colon-early-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-colon-early-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-colon-early: MB/s](./ryml-bm-parse-colon-early-all-mega_bytes_per_second.png)](./ryml-bm-parse-colon-early-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-colon-early: CPU time](./ryml-bm-parse-colon-early-all-cpu_time_ms.png)](./ryml-bm-parse-colon-early-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                 parse benchmark: colon-early                                                |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  510.08 |  34.52x | 3352.29% |          1.57 |       0.03x |     -97.10% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  235.07 |  15.91x | 1490.94% |          3.41 |       0.06x |     -93.71% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  489.01 |  33.10x | 3209.67% |          1.64 |       0.03x |     -96.98% |
| ryml_yaml_ievt_resize_inplace_reuse              |  490.44 |  33.19x | 3219.35% |          1.63 |       0.03x |     -96.99% |
| ryml_yaml_ievt_resize_inplace_reserve            |  494.11 |  33.44x | 3244.18% |          1.62 |       0.03x |     -97.01% |
| ryml_yaml_ievt_resize_inplace                    |  242.93 |  16.44x | 1544.18% |          3.30 |       0.06x |     -93.92% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  514.16 |  34.80x | 3379.86% |          1.56 |       0.03x |     -97.13% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  171.57 |  11.61x | 1061.21% |          4.67 |       0.09x |     -91.39% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  513.68 |  34.77x | 3376.66% |          1.56 |       0.03x |     -97.12% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  499.79 |  33.83x | 3282.64% |          1.60 |       0.03x |     -97.04% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  499.55 |  33.81x | 3281.02% |          1.60 |       0.03x |     -97.04% |
| ryml_yaml_ievt_noresize_inplace                  |  249.85 |  16.91x | 1591.03% |          3.21 |       0.06x |     -94.09% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  488.35 |  33.05x | 3205.20% |          1.64 |       0.03x |     -96.97% |
| ryml_yaml_tree_inplace_nofilter                  |  495.98 |  33.57x | 3256.81% |          1.62 |       0.03x |     -97.02% |
| ryml_yaml_tree_inplace_reuse_reserve             |  448.86 |  30.38x | 2937.91% |          1.78 |       0.03x |     -96.71% |
| ryml_yaml_tree_inplace_reuse                     |  420.29 |  28.45x | 2744.52% |          1.91 |       0.04x |     -96.48% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  489.81 |  33.15x | 3215.05% |          1.64 |       0.03x |     -96.98% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  469.27 |  31.76x | 3076.08% |          1.71 |       0.03x |     -96.85% |
| ryml_yaml_tree_inplace_reserve                   |  422.92 |  28.62x | 2762.39% |          1.89 |       0.03x |     -96.51% |
| ryml_yaml_tree_inplace                           |  490.82 |  33.22x | 3221.92% |          1.63 |       0.03x |     -96.99% |
| ryml_yaml_tree_arena_nofilter_reserve            |  495.94 |  33.57x | 3256.53% |          1.62 |       0.03x |     -97.02% |
| ryml_yaml_tree_arena_nofilter                    |  488.27 |  33.05x | 3204.63% |          1.64 |       0.03x |     -96.97% |
| ryml_yaml_tree_arena_reuse_reserve               |  478.36 |  32.38x | 3137.56% |          1.67 |       0.03x |     -96.91% |
| ryml_yaml_tree_arena_reuse                       |  479.30 |  32.44x | 3143.92% |          1.67 |       0.03x |     -96.92% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  496.77 |  33.62x | 3262.17% |          1.61 |       0.03x |     -97.03% |
| ryml_yaml_tree_arena_reuse_nofilter              |  497.41 |  33.66x | 3266.49% |          1.61 |       0.03x |     -97.03% |
| ryml_yaml_tree_arena_reserve                     |  480.24 |  32.50x | 3150.33% |          1.67 |       0.03x |     -96.92% |
| ryml_yaml_tree_arena                             |  480.87 |  32.55x | 3154.55% |          1.67 |       0.03x |     -96.93% |
| libyaml_arena                                    |  109.69 |   7.42x |  642.36% |          7.30 |       0.13x |     -86.53% |
| libyaml_arena_reuse                              |  114.35 |   7.74x |  673.92% |          7.01 |       0.13x |     -87.08% |
| libfyaml_arena                                   |  281.54 |  19.06x | 1805.50% |          2.85 |       0.05x |     -94.75% |
| yamlcpp_arena                                    |   14.78 |   1.00x |    0.00% |         54.22 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

