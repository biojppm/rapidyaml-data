## parse benchmark: cjk-dquo

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-cjk-dquo-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-cjk-dquo-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: cjk-dquo

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-cjk-dquo-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-cjk-dquo-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-cjk-dquo: MB/s](./ryml-bm-parse-cjk-dquo-all-mega_bytes_per_second.png)](./ryml-bm-parse-cjk-dquo-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-cjk-dquo: CPU time](./ryml-bm-parse-cjk-dquo-all-cpu_time_ms.png)](./ryml-bm-parse-cjk-dquo-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                  parse benchmark: cjk-dquo                                                  |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  663.46 |  36.63x | 3563.28% |          0.49 |       0.03x |     -97.27% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  345.74 |  19.09x | 1808.98% |          0.95 |       0.05x |     -94.76% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  696.78 |  38.47x | 3747.23% |          0.47 |       0.03x |     -97.40% |
| ryml_yaml_ievt_resize_inplace_reuse              |  690.02 |  38.10x | 3709.88% |          0.47 |       0.03x |     -97.38% |
| ryml_yaml_ievt_resize_inplace_reserve            |  684.71 |  37.81x | 3680.61% |          0.48 |       0.03x |     -97.35% |
| ryml_yaml_ievt_resize_inplace                    |  356.05 |  19.66x | 1865.89% |          0.92 |       0.05x |     -94.91% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  613.90 |  33.90x | 3289.60% |          0.53 |       0.03x |     -97.05% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  210.25 |  11.61x | 1060.90% |          1.56 |       0.09x |     -91.39% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  621.25 |  34.30x | 3330.21% |          0.53 |       0.03x |     -97.08% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  642.30 |  35.46x | 3446.45% |          0.51 |       0.03x |     -97.18% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  641.64 |  35.43x | 3442.79% |          0.51 |       0.03x |     -97.18% |
| ryml_yaml_ievt_noresize_inplace                  |  322.92 |  17.83x | 1683.00% |          1.01 |       0.06x |     -94.39% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  604.94 |  33.40x | 3240.12% |          0.54 |       0.03x |     -97.01% |
| ryml_yaml_tree_inplace_nofilter                  |  598.95 |  33.07x | 3207.07% |          0.55 |       0.03x |     -96.98% |
| ryml_yaml_tree_inplace_reuse_reserve             |  601.50 |  33.21x | 3221.13% |          0.54 |       0.03x |     -96.99% |
| ryml_yaml_tree_inplace_reuse                     |  600.35 |  33.15x | 3214.81% |          0.55 |       0.03x |     -96.98% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  596.38 |  32.93x | 3192.90% |          0.55 |       0.03x |     -96.96% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  609.20 |  33.64x | 3263.65% |          0.54 |       0.03x |     -97.03% |
| ryml_yaml_tree_inplace_reserve                   |  608.02 |  33.57x | 3257.16% |          0.54 |       0.03x |     -97.02% |
| ryml_yaml_tree_inplace                           |  608.61 |  33.60x | 3260.40% |          0.54 |       0.03x |     -97.02% |
| ryml_yaml_tree_arena_nofilter_reserve            |  599.56 |  33.10x | 3210.45% |          0.55 |       0.03x |     -96.98% |
| ryml_yaml_tree_arena_nofilter                    |  600.30 |  33.15x | 3214.55% |          0.55 |       0.03x |     -96.98% |
| ryml_yaml_tree_arena_reuse_reserve               |  601.10 |  33.19x | 3218.97% |          0.54 |       0.03x |     -96.99% |
| ryml_yaml_tree_arena_reuse                       |  596.50 |  32.94x | 3193.55% |          0.55 |       0.03x |     -96.96% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  593.05 |  32.75x | 3174.52% |          0.55 |       0.03x |     -96.95% |
| ryml_yaml_tree_arena_reuse_nofilter              |  596.69 |  32.95x | 3194.62% |          0.55 |       0.03x |     -96.96% |
| ryml_yaml_tree_arena_reserve                     |  597.36 |  32.98x | 3198.28% |          0.55 |       0.03x |     -96.97% |
| ryml_yaml_tree_arena                             |  591.57 |  32.66x | 3166.32% |          0.55 |       0.03x |     -96.94% |
| libyaml_arena                                    |  133.82 |   7.39x |  638.90% |          2.45 |       0.14x |     -86.47% |
| libyaml_arena_reuse                              |  133.18 |   7.35x |  635.35% |          2.46 |       0.14x |     -86.40% |
| libfyaml_arena                                   |    2.03 |   0.11x |  -88.79% |        161.18 |       8.92x |     791.96% |
| yamlcpp_arena                                    |   18.11 |   1.00x |    0.00% |         18.07 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

