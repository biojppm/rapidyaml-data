## parse benchmark: scalar_squot_singleline

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-scalar_squot_singleline-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-scalar_squot_singleline-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: scalar_squot_singleline

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-scalar_squot_singleline-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-scalar_squot_singleline-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-scalar_squot_singleline: MB/s](./ryml-bm-parse-scalar_squot_singleline-all-mega_bytes_per_second.png)](./ryml-bm-parse-scalar_squot_singleline-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-scalar_squot_singleline: CPU time](./ryml-bm-parse-scalar_squot_singleline-all-cpu_time_ms.png)](./ryml-bm-parse-scalar_squot_singleline-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                           parse benchmark: scalar_squot_singleline                                          |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  551.42 |  34.43x | 3342.53% |          0.01 |       0.03x |     -97.10% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  290.20 |  18.12x | 1711.69% |          0.02 |       0.06x |     -94.48% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  557.47 |  34.80x | 3380.29% |          0.01 |       0.03x |     -97.13% |
| ryml_yaml_ievt_resize_inplace_reuse              |  531.50 |  33.18x | 3218.14% |          0.01 |       0.03x |     -96.99% |
| ryml_yaml_ievt_resize_inplace_reserve            |  531.47 |  33.18x | 3217.94% |          0.01 |       0.03x |     -96.99% |
| ryml_yaml_ievt_resize_inplace                    |  275.49 |  17.20x | 1619.90% |          0.02 |       0.06x |     -94.19% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  613.65 |  38.31x | 3730.98% |          0.01 |       0.03x |     -97.39% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  196.72 |  12.28x | 1128.12% |          0.02 |       0.08x |     -91.86% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  609.30 |  38.04x | 3703.82% |          0.01 |       0.03x |     -97.37% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  578.74 |  36.13x | 3513.08% |          0.01 |       0.03x |     -97.23% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  575.53 |  35.93x | 3493.05% |          0.01 |       0.03x |     -97.22% |
| ryml_yaml_ievt_noresize_inplace                  |  282.20 |  17.62x | 1661.76% |          0.02 |       0.06x |     -94.32% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  570.63 |  35.62x | 3462.43% |          0.01 |       0.03x |     -97.19% |
| ryml_yaml_tree_inplace_nofilter                  |  535.54 |  33.43x | 3243.39% |          0.01 |       0.03x |     -97.01% |
| ryml_yaml_tree_inplace_reuse_reserve             |  546.13 |  34.09x | 3309.47% |          0.01 |       0.03x |     -97.07% |
| ryml_yaml_tree_inplace_reuse                     |  547.05 |  34.15x | 3315.23% |          0.01 |       0.03x |     -97.07% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  575.02 |  35.90x | 3489.86% |          0.01 |       0.03x |     -97.21% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  575.56 |  35.93x | 3493.23% |          0.01 |       0.03x |     -97.22% |
| ryml_yaml_tree_inplace_reserve                   |  539.42 |  33.68x | 3267.57% |          0.01 |       0.03x |     -97.03% |
| ryml_yaml_tree_inplace                           |  512.99 |  32.03x | 3102.60% |          0.01 |       0.03x |     -96.88% |
| ryml_yaml_tree_arena_nofilter_reserve            |  565.96 |  35.33x | 3433.31% |          0.01 |       0.03x |     -97.17% |
| ryml_yaml_tree_arena_nofilter                    |  541.09 |  33.78x | 3278.04% |          0.01 |       0.03x |     -97.04% |
| ryml_yaml_tree_arena_reuse_reserve               |  543.58 |  33.94x | 3293.55% |          0.01 |       0.03x |     -97.05% |
| ryml_yaml_tree_arena_reuse                       |  544.55 |  34.00x | 3299.61% |          0.01 |       0.03x |     -97.06% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  572.87 |  35.76x | 3476.44% |          0.01 |       0.03x |     -97.20% |
| ryml_yaml_tree_arena_reuse_nofilter              |  537.32 |  33.54x | 3254.46% |          0.01 |       0.03x |     -97.02% |
| ryml_yaml_tree_arena_reserve                     |  536.73 |  33.51x | 3250.79% |          0.01 |       0.03x |     -97.02% |
| ryml_yaml_tree_arena                             |  523.40 |  32.68x | 3167.60% |          0.01 |       0.03x |     -96.94% |
| libyaml_arena                                    |   89.44 |   5.58x |  458.36% |          0.05 |       0.18x |     -82.09% |
| libyaml_arena_reuse                              |   90.01 |   5.62x |  461.92% |          0.05 |       0.18x |     -82.20% |
| libfyaml_arena                                   |   63.31 |   3.95x |  295.26% |          0.08 |       0.25x |     -74.70% |
| yamlcpp_arena                                    |   16.02 |   1.00x |    0.00% |          0.30 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

