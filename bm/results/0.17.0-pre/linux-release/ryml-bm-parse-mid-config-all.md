## parse benchmark: mid-config

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-mid-config-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-mid-config-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: mid-config

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-mid-config-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-mid-config-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-mid-config: MB/s](./ryml-bm-parse-mid-config-all-mega_bytes_per_second.png)](./ryml-bm-parse-mid-config-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-mid-config: CPU time](./ryml-bm-parse-mid-config-all-cpu_time_ms.png)](./ryml-bm-parse-mid-config-all-cpu_time_ms.png)

```
+------------------------------------------------------------------------------------------------------------------------------+
|                                                 parse benchmark: mid-config                                                  |
+--------------------------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |   MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+-----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  315.54 |  30.36x |  2936.24% |          2.03 |       0.03x |     -96.71% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  167.45 |  16.11x |  1511.25% |          3.82 |       0.06x |     -93.79% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  315.01 |  30.31x |  2931.22% |          2.03 |       0.03x |     -96.70% |
| ryml_yaml_ievt_resize_inplace_reuse              |  316.33 |  30.44x |  2943.85% |          2.02 |       0.03x |     -96.71% |
| ryml_yaml_ievt_resize_inplace_reserve            |  315.63 |  30.37x |  2937.19% |          2.03 |       0.03x |     -96.71% |
| ryml_yaml_ievt_resize_inplace                    |  166.40 |  16.01x |  1501.18% |          3.84 |       0.06x |     -93.75% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  344.29 |  33.13x |  3212.92% |          1.86 |       0.03x |     -96.98% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  115.62 |  11.13x |  1012.56% |          5.53 |       0.09x |     -91.01% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  343.83 |  33.08x |  3208.48% |          1.86 |       0.03x |     -96.98% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  343.80 |  33.08x |  3208.23% |          1.86 |       0.03x |     -96.98% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  343.22 |  33.03x |  3202.62% |          1.86 |       0.03x |     -96.97% |
| ryml_yaml_ievt_noresize_inplace                  |  174.24 |  16.77x |  1576.62% |          3.67 |       0.06x |     -94.04% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  321.03 |  30.89x |  2989.13% |          1.99 |       0.03x |     -96.76% |
| ryml_yaml_tree_inplace_nofilter                  |  320.82 |  30.87x |  2987.13% |          1.99 |       0.03x |     -96.76% |
| ryml_yaml_tree_inplace_reuse_reserve             |  321.29 |  30.92x |  2991.58% |          1.99 |       0.03x |     -96.77% |
| ryml_yaml_tree_inplace_reuse                     |  320.88 |  30.88x |  2987.68% |          1.99 |       0.03x |     -96.76% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  319.52 |  30.75x |  2974.55% |          2.00 |       0.03x |     -96.75% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  320.22 |  30.81x |  2981.36% |          2.00 |       0.03x |     -96.75% |
| ryml_yaml_tree_inplace_reserve                   |  320.47 |  30.84x |  2983.75% |          1.99 |       0.03x |     -96.76% |
| ryml_yaml_tree_inplace                           |  319.63 |  30.76x |  2975.67% |          2.00 |       0.03x |     -96.75% |
| ryml_yaml_tree_arena_nofilter_reserve            |  314.49 |  30.26x |  2926.16% |          2.03 |       0.03x |     -96.70% |
| ryml_yaml_tree_arena_nofilter                    |  313.65 |  30.18x |  2918.09% |          2.04 |       0.03x |     -96.69% |
| ryml_yaml_tree_arena_reuse_reserve               |  314.64 |  30.28x |  2927.64% |          2.03 |       0.03x |     -96.70% |
| ryml_yaml_tree_arena_reuse                       |  313.58 |  30.17x |  2917.38% |          2.04 |       0.03x |     -96.69% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  312.04 |  30.03x |  2902.56% |          2.05 |       0.03x |     -96.67% |
| ryml_yaml_tree_arena_reuse_nofilter              |  311.56 |  29.98x |  2897.95% |          2.05 |       0.03x |     -96.66% |
| ryml_yaml_tree_arena_reserve                     |  309.81 |  29.81x |  2881.18% |          2.06 |       0.03x |     -96.65% |
| ryml_yaml_tree_arena                             |  315.32 |  30.34x |  2934.12% |          2.03 |       0.03x |     -96.70% |
| libyaml_arena                                    |   65.79 |   6.33x |   533.09% |          9.72 |       0.16x |     -84.20% |
| libyaml_arena_reuse                              |   68.37 |   6.58x |   557.86% |          9.35 |       0.15x |     -84.80% |
| libfyaml_arena                                   | 2006.44 | 193.07x | 19206.95% |          0.32 |       0.01x |     -99.48% |
| yamlcpp_arena                                    |   10.39 |   1.00x |     0.00% |         61.51 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+-----------+---------------+-------------+-------------+
```

