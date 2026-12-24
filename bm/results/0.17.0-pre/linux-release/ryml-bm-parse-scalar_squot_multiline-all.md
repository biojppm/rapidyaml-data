## parse benchmark: scalar_squot_multiline

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-scalar_squot_multiline-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-scalar_squot_multiline-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: scalar_squot_multiline

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-scalar_squot_multiline-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-scalar_squot_multiline-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-scalar_squot_multiline: MB/s](./ryml-bm-parse-scalar_squot_multiline-all-mega_bytes_per_second.png)](./ryml-bm-parse-scalar_squot_multiline-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-scalar_squot_multiline: CPU time](./ryml-bm-parse-scalar_squot_multiline-all-cpu_time_ms.png)](./ryml-bm-parse-scalar_squot_multiline-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                           parse benchmark: scalar_squot_multiline                                           |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   | 1033.17 |  36.86x | 3586.33% |          0.07 |       0.03x |     -97.29% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  519.54 |  18.54x | 1753.70% |          0.14 |       0.05x |     -94.61% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     | 1031.77 |  36.81x | 3581.36% |          0.07 |       0.03x |     -97.28% |
| ryml_yaml_ievt_resize_inplace_reuse              |  374.51 |  13.36x | 1236.25% |          0.19 |       0.07x |     -92.52% |
| ryml_yaml_ievt_resize_inplace_reserve            |  368.91 |  13.16x | 1216.27% |          0.20 |       0.08x |     -92.40% |
| ryml_yaml_ievt_resize_inplace                    |  187.67 |   6.70x |  569.59% |          0.39 |       0.15x |     -85.07% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve | 1059.79 |  37.81x | 3681.32% |          0.07 |       0.03x |     -97.36% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  351.20 |  12.53x | 1153.08% |          0.21 |       0.08x |     -92.02% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   | 1067.13 |  38.08x | 3707.50% |          0.07 |       0.03x |     -97.37% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  379.19 |  13.53x | 1252.93% |          0.19 |       0.07x |     -92.61% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  369.02 |  13.17x | 1216.65% |          0.20 |       0.08x |     -92.40% |
| ryml_yaml_ievt_noresize_inplace                  |  189.22 |   6.75x |  575.13% |          0.38 |       0.15x |     -85.19% |
| ryml_yaml_tree_inplace_nofilter_reserve          | 1041.08 |  37.15x | 3614.55% |          0.07 |       0.03x |     -97.31% |
| ryml_yaml_tree_inplace_nofilter                  | 1031.12 |  36.79x | 3579.03% |          0.07 |       0.03x |     -97.28% |
| ryml_yaml_tree_inplace_reuse_reserve             |  386.17 |  13.78x | 1277.85% |          0.19 |       0.07x |     -92.74% |
| ryml_yaml_tree_inplace_reuse                     |  383.56 |  13.69x | 1268.54% |          0.19 |       0.07x |     -92.69% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    | 1043.06 |  37.22x | 3621.63% |          0.07 |       0.03x |     -97.31% |
| ryml_yaml_tree_inplace_reuse_nofilter            | 1042.06 |  37.18x | 3618.06% |          0.07 |       0.03x |     -97.31% |
| ryml_yaml_tree_inplace_reserve                   |  385.68 |  13.76x | 1276.09% |          0.19 |       0.07x |     -92.73% |
| ryml_yaml_tree_inplace                           |  383.91 |  13.70x | 1269.79% |          0.19 |       0.07x |     -92.70% |
| ryml_yaml_tree_arena_nofilter_reserve            | 1016.82 |  36.28x | 3528.01% |          0.07 |       0.03x |     -97.24% |
| ryml_yaml_tree_arena_nofilter                    | 1010.81 |  36.07x | 3506.56% |          0.07 |       0.03x |     -97.23% |
| ryml_yaml_tree_arena_reuse_reserve               |  382.77 |  13.66x | 1265.72% |          0.19 |       0.07x |     -92.68% |
| ryml_yaml_tree_arena_reuse                       |  379.18 |  13.53x | 1252.93% |          0.19 |       0.07x |     -92.61% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  998.27 |  35.62x | 3461.80% |          0.07 |       0.03x |     -97.19% |
| ryml_yaml_tree_arena_reuse_nofilter              | 1001.27 |  35.73x | 3472.51% |          0.07 |       0.03x |     -97.20% |
| ryml_yaml_tree_arena_reserve                     |  386.49 |  13.79x | 1278.98% |          0.19 |       0.07x |     -92.75% |
| ryml_yaml_tree_arena                             |  384.48 |  13.72x | 1271.81% |          0.19 |       0.07x |     -92.71% |
| libyaml_arena                                    |  144.47 |   5.15x |  415.47% |          0.50 |       0.19x |     -80.60% |
| libyaml_arena_reuse                              |  145.11 |   5.18x |  417.74% |          0.50 |       0.19x |     -80.69% |
| libfyaml_arena                                   |  166.20 |   5.93x |  493.00% |          0.43 |       0.17x |     -83.14% |
| yamlcpp_arena                                    |   28.03 |   1.00x |    0.00% |          2.58 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

