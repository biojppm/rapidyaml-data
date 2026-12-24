## parse benchmark: mid-colon

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-mid-colon-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-mid-colon-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: mid-colon

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-mid-colon-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-mid-colon-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-mid-colon: MB/s](./ryml-bm-parse-mid-colon-all-mega_bytes_per_second.png)](./ryml-bm-parse-mid-colon-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-mid-colon: CPU time](./ryml-bm-parse-mid-colon-all-cpu_time_ms.png)](./ryml-bm-parse-mid-colon-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                  parse benchmark: mid-colon                                                 |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  363.63 |  35.60x | 3460.25% |          1.87 |       0.03x |     -97.19% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  194.82 |  19.07x | 1807.44% |          3.49 |       0.05x |     -94.76% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  361.63 |  35.41x | 3440.67% |          1.88 |       0.03x |     -97.18% |
| ryml_yaml_ievt_resize_inplace_reuse              |  362.29 |  35.47x | 3447.07% |          1.88 |       0.03x |     -97.18% |
| ryml_yaml_ievt_resize_inplace_reserve            |  363.11 |  35.55x | 3455.14% |          1.87 |       0.03x |     -97.19% |
| ryml_yaml_ievt_resize_inplace                    |  193.97 |  18.99x | 1799.12% |          3.50 |       0.05x |     -94.73% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  411.28 |  40.27x | 3926.79% |          1.65 |       0.02x |     -97.52% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  138.35 |  13.55x | 1254.56% |          4.91 |       0.07x |     -92.62% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  409.23 |  40.07x | 3906.70% |          1.66 |       0.02x |     -97.50% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  410.48 |  40.19x | 3918.96% |          1.66 |       0.02x |     -97.51% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  409.40 |  40.08x | 3908.36% |          1.66 |       0.02x |     -97.51% |
| ryml_yaml_ievt_noresize_inplace                  |  208.34 |  20.40x | 1939.84% |          3.26 |       0.05x |     -95.10% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  374.63 |  36.68x | 3567.95% |          1.81 |       0.03x |     -97.27% |
| ryml_yaml_tree_inplace_nofilter                  |  374.28 |  36.64x | 3564.45% |          1.82 |       0.03x |     -97.27% |
| ryml_yaml_tree_inplace_reuse_reserve             |  374.55 |  36.67x | 3567.17% |          1.81 |       0.03x |     -97.27% |
| ryml_yaml_tree_inplace_reuse                     |  374.43 |  36.66x | 3565.99% |          1.81 |       0.03x |     -97.27% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  374.94 |  36.71x | 3570.94% |          1.81 |       0.03x |     -97.28% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  374.89 |  36.70x | 3570.45% |          1.81 |       0.03x |     -97.28% |
| ryml_yaml_tree_inplace_reserve                   |  374.32 |  36.65x | 3564.86% |          1.82 |       0.03x |     -97.27% |
| ryml_yaml_tree_inplace                           |  374.22 |  36.64x | 3563.88% |          1.82 |       0.03x |     -97.27% |
| ryml_yaml_tree_arena_nofilter_reserve            |  365.84 |  35.82x | 3481.86% |          1.86 |       0.03x |     -97.21% |
| ryml_yaml_tree_arena_nofilter                    |  364.86 |  35.72x | 3472.26% |          1.86 |       0.03x |     -97.20% |
| ryml_yaml_tree_arena_reuse_reserve               |  366.37 |  35.87x | 3487.00% |          1.85 |       0.03x |     -97.21% |
| ryml_yaml_tree_arena_reuse                       |  364.20 |  35.66x | 3465.76% |          1.87 |       0.03x |     -97.20% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  363.84 |  35.62x | 3462.25% |          1.87 |       0.03x |     -97.19% |
| ryml_yaml_tree_arena_reuse_nofilter              |  365.64 |  35.80x | 3479.89% |          1.86 |       0.03x |     -97.21% |
| ryml_yaml_tree_arena_reserve                     |  363.85 |  35.62x | 3462.40% |          1.87 |       0.03x |     -97.19% |
| ryml_yaml_tree_arena                             |  365.52 |  35.79x | 3478.75% |          1.86 |       0.03x |     -97.21% |
| libyaml_arena                                    |   58.34 |   5.71x |  471.23% |         11.65 |       0.18x |     -82.49% |
| libyaml_arena_reuse                              |   54.35 |   5.32x |  432.15% |         12.50 |       0.19x |     -81.21% |
| libfyaml_arena                                   |    0.08 |   0.01x |  -99.17% |       8049.93 |     120.98x |   11998.50% |
| yamlcpp_arena                                    |   10.21 |   1.00x |    0.00% |         66.54 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

