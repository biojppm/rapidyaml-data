## parse benchmark: scalar_block_literal_singleline

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-scalar_block_literal_singleline-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-scalar_block_literal_singleline-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: scalar_block_literal_singleline

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-scalar_block_literal_singleline-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-scalar_block_literal_singleline-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-scalar_block_literal_singleline: MB/s](./ryml-bm-parse-scalar_block_literal_singleline-all-mega_bytes_per_second.png)](./ryml-bm-parse-scalar_block_literal_singleline-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-scalar_block_literal_singleline: CPU time](./ryml-bm-parse-scalar_block_literal_singleline-all-cpu_time_ms.png)](./ryml-bm-parse-scalar_block_literal_singleline-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                       parse benchmark: scalar_block_literal_singleline                                      |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  503.89 |  28.56x | 2755.52% |          0.01 |       0.04x |     -96.50% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  261.13 |  14.80x | 1379.82% |          0.02 |       0.07x |     -93.24% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  503.96 |  28.56x | 2755.94% |          0.01 |       0.04x |     -96.50% |
| ryml_yaml_ievt_resize_inplace_reuse              |  320.74 |  18.18x | 1717.61% |          0.02 |       0.06x |     -94.50% |
| ryml_yaml_ievt_resize_inplace_reserve            |  319.81 |  18.12x | 1712.33% |          0.02 |       0.06x |     -94.48% |
| ryml_yaml_ievt_resize_inplace                    |  163.89 |   9.29x |  828.78% |          0.03 |       0.11x |     -89.23% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  527.17 |  29.87x | 2887.45% |          0.01 |       0.03x |     -96.65% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  168.97 |   9.58x |  857.54% |          0.03 |       0.10x |     -89.56% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  527.99 |  29.92x | 2892.07% |          0.01 |       0.03x |     -96.66% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  328.67 |  18.63x | 1762.55% |          0.02 |       0.05x |     -94.63% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  327.27 |  18.55x | 1754.63% |          0.02 |       0.05x |     -94.61% |
| ryml_yaml_ievt_noresize_inplace                  |  160.35 |   9.09x |  808.70% |          0.03 |       0.11x |     -89.00% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  505.42 |  28.64x | 2764.17% |          0.01 |       0.03x |     -96.51% |
| ryml_yaml_tree_inplace_nofilter                  |  480.99 |  27.26x | 2625.78% |          0.01 |       0.04x |     -96.33% |
| ryml_yaml_tree_inplace_reuse_reserve             |  302.96 |  17.17x | 1616.86% |          0.02 |       0.06x |     -94.18% |
| ryml_yaml_tree_inplace_reuse                     |  302.89 |  17.16x | 1616.46% |          0.02 |       0.06x |     -94.17% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  504.15 |  28.57x | 2757.01% |          0.01 |       0.04x |     -96.50% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  505.12 |  28.63x | 2762.52% |          0.01 |       0.03x |     -96.51% |
| ryml_yaml_tree_inplace_reserve                   |  299.86 |  16.99x | 1599.29% |          0.02 |       0.06x |     -94.12% |
| ryml_yaml_tree_inplace                           |  290.97 |  16.49x | 1548.92% |          0.02 |       0.06x |     -93.94% |
| ryml_yaml_tree_arena_nofilter_reserve            |  500.01 |  28.34x | 2733.51% |          0.01 |       0.04x |     -96.47% |
| ryml_yaml_tree_arena_nofilter                    |  474.31 |  26.88x | 2587.86% |          0.01 |       0.04x |     -96.28% |
| ryml_yaml_tree_arena_reuse_reserve               |  302.44 |  17.14x | 1613.89% |          0.02 |       0.06x |     -94.17% |
| ryml_yaml_tree_arena_reuse                       |  302.16 |  17.12x | 1612.30% |          0.02 |       0.06x |     -94.16% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  504.50 |  28.59x | 2758.96% |          0.01 |       0.03x |     -96.50% |
| ryml_yaml_tree_arena_reuse_nofilter              |  476.12 |  26.98x | 2598.15% |          0.01 |       0.04x |     -96.29% |
| ryml_yaml_tree_arena_reserve                     |  299.10 |  16.95x | 1595.00% |          0.02 |       0.06x |     -94.10% |
| ryml_yaml_tree_arena                             |  294.79 |  16.71x | 1570.56% |          0.02 |       0.06x |     -94.01% |
| libyaml_arena                                    |  104.70 |   5.93x |  493.33% |          0.05 |       0.17x |     -83.15% |
| libyaml_arena_reuse                              |  104.11 |   5.90x |  490.00% |          0.05 |       0.17x |     -83.05% |
| libfyaml_arena                                   |   69.07 |   3.91x |  291.43% |          0.08 |       0.26x |     -74.45% |
| yamlcpp_arena                                    |   17.65 |   1.00x |    0.00% |          0.30 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

