## parse benchmark: scalar_block_folded_singleline

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-scalar_block_folded_singleline-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-scalar_block_folded_singleline-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: scalar_block_folded_singleline

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-scalar_block_folded_singleline-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-scalar_block_folded_singleline-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-scalar_block_folded_singleline: MB/s](./ryml-bm-parse-scalar_block_folded_singleline-all-mega_bytes_per_second.png)](./ryml-bm-parse-scalar_block_folded_singleline-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-scalar_block_folded_singleline: CPU time](./ryml-bm-parse-scalar_block_folded_singleline-all-cpu_time_ms.png)](./ryml-bm-parse-scalar_block_folded_singleline-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                       parse benchmark: scalar_block_folded_singleline                                       |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  504.65 |  28.58x | 2758.23% |          0.01 |       0.03x |     -96.50% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  260.24 |  14.74x | 1373.96% |          0.02 |       0.07x |     -93.22% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  505.45 |  28.63x | 2762.76% |          0.01 |       0.03x |     -96.51% |
| ryml_yaml_ievt_resize_inplace_reuse              |  323.90 |  18.34x | 1734.49% |          0.02 |       0.05x |     -94.55% |
| ryml_yaml_ievt_resize_inplace_reserve            |  324.19 |  18.36x | 1736.17% |          0.02 |       0.05x |     -94.55% |
| ryml_yaml_ievt_resize_inplace                    |  164.86 |   9.34x |  833.74% |          0.03 |       0.11x |     -89.29% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  532.30 |  30.15x | 2914.85% |          0.01 |       0.03x |     -96.68% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  172.92 |   9.79x |  879.42% |          0.03 |       0.10x |     -89.79% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  532.75 |  30.17x | 2917.38% |          0.01 |       0.03x |     -96.69% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  333.65 |  18.90x | 1789.75% |          0.02 |       0.05x |     -94.71% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  335.53 |  19.00x | 1800.38% |          0.02 |       0.05x |     -94.74% |
| ryml_yaml_ievt_noresize_inplace                  |  163.44 |   9.26x |  825.72% |          0.03 |       0.11x |     -89.20% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  504.96 |  28.60x | 2760.01% |          0.01 |       0.03x |     -96.50% |
| ryml_yaml_tree_inplace_nofilter                  |  480.31 |  27.20x | 2620.36% |          0.01 |       0.04x |     -96.32% |
| ryml_yaml_tree_inplace_reuse_reserve             |  322.87 |  18.29x | 1728.66% |          0.02 |       0.05x |     -94.53% |
| ryml_yaml_tree_inplace_reuse                     |  322.76 |  18.28x | 1728.07% |          0.02 |       0.05x |     -94.53% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  505.25 |  28.62x | 2761.65% |          0.01 |       0.03x |     -96.51% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  504.60 |  28.58x | 2757.97% |          0.01 |       0.03x |     -96.50% |
| ryml_yaml_tree_inplace_reserve                   |  319.00 |  18.07x | 1706.73% |          0.02 |       0.06x |     -94.47% |
| ryml_yaml_tree_inplace                           |  309.03 |  17.50x | 1650.29% |          0.02 |       0.06x |     -94.29% |
| ryml_yaml_tree_arena_nofilter_reserve            |  498.69 |  28.24x | 2724.49% |          0.01 |       0.04x |     -96.46% |
| ryml_yaml_tree_arena_nofilter                    |  475.17 |  26.91x | 2591.28% |          0.01 |       0.04x |     -96.28% |
| ryml_yaml_tree_arena_reuse_reserve               |  321.01 |  18.18x | 1718.14% |          0.02 |       0.06x |     -94.50% |
| ryml_yaml_tree_arena_reuse                       |  321.11 |  18.19x | 1718.69% |          0.02 |       0.05x |     -94.50% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  502.42 |  28.46x | 2745.61% |          0.01 |       0.04x |     -96.49% |
| ryml_yaml_tree_arena_reuse_nofilter              |  470.44 |  26.65x | 2564.51% |          0.01 |       0.04x |     -96.25% |
| ryml_yaml_tree_arena_reserve                     |  315.80 |  17.89x | 1688.65% |          0.02 |       0.06x |     -94.41% |
| ryml_yaml_tree_arena                             |  312.89 |  17.72x | 1672.13% |          0.02 |       0.06x |     -94.36% |
| libyaml_arena                                    |  104.66 |   5.93x |  492.76% |          0.05 |       0.17x |     -83.13% |
| libyaml_arena_reuse                              |  104.56 |   5.92x |  492.24% |          0.05 |       0.17x |     -83.11% |
| libfyaml_arena                                   |   68.68 |   3.89x |  289.00% |          0.08 |       0.26x |     -74.29% |
| yamlcpp_arena                                    |   17.66 |   1.00x |    0.00% |          0.30 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

