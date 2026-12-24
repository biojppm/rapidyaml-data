## parse benchmark: scalar_dquot_multiline

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-scalar_dquot_multiline-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-scalar_dquot_multiline-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: scalar_dquot_multiline

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-scalar_dquot_multiline-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-scalar_dquot_multiline-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-scalar_dquot_multiline: MB/s](./ryml-bm-parse-scalar_dquot_multiline-all-mega_bytes_per_second.png)](./ryml-bm-parse-scalar_dquot_multiline-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-scalar_dquot_multiline: CPU time](./ryml-bm-parse-scalar_dquot_multiline-all-cpu_time_ms.png)](./ryml-bm-parse-scalar_dquot_multiline-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                           parse benchmark: scalar_dquot_multiline                                           |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  902.05 |  36.72x | 3571.71% |          0.08 |       0.03x |     -97.28% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  429.08 |  17.47x | 1646.54% |          0.17 |       0.06x |     -94.27% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  900.54 |  36.66x | 3565.55% |          0.08 |       0.03x |     -97.27% |
| ryml_yaml_ievt_resize_inplace_reuse              |  266.49 |  10.85x |  984.74% |          0.27 |       0.09x |     -90.78% |
| ryml_yaml_ievt_resize_inplace_reserve            |  264.32 |  10.76x |  975.90% |          0.27 |       0.09x |     -90.71% |
| ryml_yaml_ievt_resize_inplace                    |  132.05 |   5.37x |  437.49% |          0.55 |       0.19x |     -81.39% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  779.74 |  31.74x | 3073.84% |          0.09 |       0.03x |     -96.85% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  247.63 |  10.08x |  907.97% |          0.29 |       0.10x |     -90.08% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  780.89 |  31.79x | 3078.52% |          0.09 |       0.03x |     -96.85% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  236.26 |   9.62x |  861.67% |          0.31 |       0.10x |     -89.60% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  232.12 |   9.45x |  844.84% |          0.31 |       0.11x |     -89.42% |
| ryml_yaml_ievt_noresize_inplace                  |  116.60 |   4.75x |  374.62% |          0.62 |       0.21x |     -78.93% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  756.18 |  30.78x | 2977.95% |          0.10 |       0.03x |     -96.75% |
| ryml_yaml_tree_inplace_nofilter                  |  762.34 |  31.03x | 3003.03% |          0.09 |       0.03x |     -96.78% |
| ryml_yaml_tree_inplace_reuse_reserve             |  250.41 |  10.19x |  919.26% |          0.29 |       0.10x |     -90.19% |
| ryml_yaml_tree_inplace_reuse                     |  253.12 |  10.30x |  930.29% |          0.29 |       0.10x |     -90.29% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  771.16 |  31.39x | 3038.93% |          0.09 |       0.03x |     -96.81% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  771.03 |  31.38x | 3038.39% |          0.09 |       0.03x |     -96.81% |
| ryml_yaml_tree_inplace_reserve                   |  253.67 |  10.33x |  932.52% |          0.28 |       0.10x |     -90.31% |
| ryml_yaml_tree_inplace                           |  253.54 |  10.32x |  932.00% |          0.28 |       0.10x |     -90.31% |
| ryml_yaml_tree_arena_nofilter_reserve            |  759.49 |  30.91x | 2991.42% |          0.10 |       0.03x |     -96.77% |
| ryml_yaml_tree_arena_nofilter                    |  752.36 |  30.62x | 2962.41% |          0.10 |       0.03x |     -96.73% |
| ryml_yaml_tree_arena_reuse_reserve               |  252.46 |  10.28x |  927.62% |          0.29 |       0.10x |     -90.27% |
| ryml_yaml_tree_arena_reuse                       |  252.50 |  10.28x |  927.78% |          0.29 |       0.10x |     -90.27% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  756.13 |  30.78x | 2977.73% |          0.10 |       0.03x |     -96.75% |
| ryml_yaml_tree_arena_reuse_nofilter              |  752.34 |  30.62x | 2962.33% |          0.10 |       0.03x |     -96.73% |
| ryml_yaml_tree_arena_reserve                     |  251.75 |  10.25x |  924.71% |          0.29 |       0.10x |     -90.24% |
| ryml_yaml_tree_arena                             |  252.14 |  10.26x |  926.32% |          0.29 |       0.10x |     -90.26% |
| libyaml_arena                                    |  140.68 |   5.73x |  472.64% |          0.51 |       0.17x |     -82.54% |
| libyaml_arena_reuse                              |  141.08 |   5.74x |  474.24% |          0.51 |       0.17x |     -82.59% |
| libfyaml_arena                                   |  161.45 |   6.57x |  557.18% |          0.45 |       0.15x |     -84.78% |
| yamlcpp_arena                                    |   24.57 |   1.00x |    0.00% |          2.94 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

