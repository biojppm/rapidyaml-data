## parse benchmark: scalar_dquot_singleline

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-scalar_dquot_singleline-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-scalar_dquot_singleline-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: scalar_dquot_singleline

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-scalar_dquot_singleline-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-scalar_dquot_singleline-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-scalar_dquot_singleline: MB/s](./ryml-bm-parse-scalar_dquot_singleline-all-mega_bytes_per_second.png)](./ryml-bm-parse-scalar_dquot_singleline-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-scalar_dquot_singleline: CPU time](./ryml-bm-parse-scalar_dquot_singleline-all-cpu_time_ms.png)](./ryml-bm-parse-scalar_dquot_singleline-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                           parse benchmark: scalar_dquot_singleline                                          |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  510.59 |  33.30x | 3229.84% |          0.01 |       0.03x |     -97.00% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  263.25 |  17.17x | 1616.83% |          0.02 |       0.06x |     -94.18% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  510.14 |  33.27x | 3226.94% |          0.01 |       0.03x |     -96.99% |
| ryml_yaml_ievt_resize_inplace_reuse              |  502.90 |  32.80x | 3179.69% |          0.01 |       0.03x |     -96.95% |
| ryml_yaml_ievt_resize_inplace_reserve            |  504.70 |  32.91x | 3191.43% |          0.01 |       0.03x |     -96.96% |
| ryml_yaml_ievt_resize_inplace                    |  259.59 |  16.93x | 1592.96% |          0.02 |       0.06x |     -94.09% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  499.44 |  32.57x | 3157.11% |          0.01 |       0.03x |     -96.93% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  162.74 |  10.61x |  961.30% |          0.03 |       0.09x |     -90.58% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  496.86 |  32.40x | 3140.34% |          0.01 |       0.03x |     -96.91% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  488.38 |  31.85x | 3084.98% |          0.01 |       0.03x |     -96.86% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  486.30 |  31.71x | 3071.42% |          0.01 |       0.03x |     -96.85% |
| ryml_yaml_ievt_noresize_inplace                  |  231.39 |  15.09x | 1409.03% |          0.02 |       0.07x |     -93.37% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  458.59 |  29.91x | 2890.71% |          0.01 |       0.03x |     -96.66% |
| ryml_yaml_tree_inplace_nofilter                  |  441.59 |  28.80x | 2779.85% |          0.01 |       0.03x |     -96.53% |
| ryml_yaml_tree_inplace_reuse_reserve             |  478.33 |  31.19x | 3019.47% |          0.01 |       0.03x |     -96.79% |
| ryml_yaml_tree_inplace_reuse                     |  480.56 |  31.34x | 3034.03% |          0.01 |       0.03x |     -96.81% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  485.77 |  31.68x | 3068.00% |          0.01 |       0.03x |     -96.84% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  481.96 |  31.43x | 3043.15% |          0.01 |       0.03x |     -96.82% |
| ryml_yaml_tree_inplace_reserve                   |  472.70 |  30.83x | 2982.74% |          0.01 |       0.03x |     -96.76% |
| ryml_yaml_tree_inplace                           |  450.05 |  29.35x | 2835.01% |          0.01 |       0.03x |     -96.59% |
| ryml_yaml_tree_arena_nofilter_reserve            |  475.65 |  31.02x | 3002.00% |          0.01 |       0.03x |     -96.78% |
| ryml_yaml_tree_arena_nofilter                    |  460.52 |  30.03x | 2903.33% |          0.01 |       0.03x |     -96.67% |
| ryml_yaml_tree_arena_reuse_reserve               |  476.25 |  31.06x | 3005.90% |          0.01 |       0.03x |     -96.78% |
| ryml_yaml_tree_arena_reuse                       |  475.87 |  31.03x | 3003.44% |          0.01 |       0.03x |     -96.78% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  484.01 |  31.57x | 3056.50% |          0.01 |       0.03x |     -96.83% |
| ryml_yaml_tree_arena_reuse_nofilter              |  457.71 |  29.85x | 2884.99% |          0.01 |       0.03x |     -96.65% |
| ryml_yaml_tree_arena_reserve                     |  468.32 |  30.54x | 2954.19% |          0.01 |       0.03x |     -96.73% |
| ryml_yaml_tree_arena                             |  454.35 |  29.63x | 2863.08% |          0.01 |       0.03x |     -96.63% |
| libyaml_arena                                    |   87.73 |   5.72x |  472.15% |          0.05 |       0.17x |     -82.52% |
| libyaml_arena_reuse                              |   89.42 |   5.83x |  483.16% |          0.05 |       0.17x |     -82.85% |
| libfyaml_arena                                   |   63.02 |   4.11x |  310.96% |          0.08 |       0.24x |     -75.67% |
| yamlcpp_arena                                    |   15.33 |   1.00x |    0.00% |          0.31 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

