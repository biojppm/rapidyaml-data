## parse benchmark: dq-crlf-readme

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-dq-crlf-readme-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-dq-crlf-readme-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: dq-crlf-readme

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-dq-crlf-readme-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-dq-crlf-readme-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dq-crlf-readme: MB/s](./ryml-bm-parse-dq-crlf-readme-all-mega_bytes_per_second.png)](./ryml-bm-parse-dq-crlf-readme-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dq-crlf-readme: CPU time](./ryml-bm-parse-dq-crlf-readme-all-cpu_time_ms.png)](./ryml-bm-parse-dq-crlf-readme-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                               parse benchmark: dq-crlf-readme                                               |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   | 1000.60 |  40.33x | 3933.28% |          0.16 |       0.02x |     -97.52% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  495.35 |  19.97x | 1896.69% |          0.31 |       0.05x |     -94.99% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  998.02 |  40.23x | 3922.89% |          0.16 |       0.02x |     -97.51% |
| ryml_yaml_ievt_resize_inplace_reuse              |  232.02 |   9.35x |  835.26% |          0.67 |       0.11x |     -89.31% |
| ryml_yaml_ievt_resize_inplace_reserve            |  233.90 |   9.43x |  842.83% |          0.66 |       0.11x |     -89.39% |
| ryml_yaml_ievt_resize_inplace                    |  117.40 |   4.73x |  373.23% |          1.32 |       0.21x |     -78.87% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  855.00 |  34.46x | 3346.40% |          0.18 |       0.03x |     -97.10% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  281.22 |  11.34x | 1033.54% |          0.55 |       0.09x |     -91.18% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  853.62 |  34.41x | 3340.83% |          0.18 |       0.03x |     -97.09% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  222.47 |   8.97x |  796.73% |          0.70 |       0.11x |     -88.85% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  220.65 |   8.89x |  789.42% |          0.70 |       0.11x |     -88.76% |
| ryml_yaml_ievt_noresize_inplace                  |  111.80 |   4.51x |  350.64% |          1.39 |       0.22x |     -77.81% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  774.37 |  31.21x | 3021.37% |          0.20 |       0.03x |     -96.80% |
| ryml_yaml_tree_inplace_nofilter                  |  771.29 |  31.09x | 3008.95% |          0.20 |       0.03x |     -96.78% |
| ryml_yaml_tree_inplace_reuse_reserve             |  239.53 |   9.66x |  865.51% |          0.65 |       0.10x |     -89.64% |
| ryml_yaml_tree_inplace_reuse                     |  242.88 |   9.79x |  879.02% |          0.64 |       0.10x |     -89.79% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  797.35 |  32.14x | 3113.98% |          0.19 |       0.03x |     -96.89% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  794.16 |  32.01x | 3101.15% |          0.20 |       0.03x |     -96.88% |
| ryml_yaml_tree_inplace_reserve                   |  237.28 |   9.56x |  856.46% |          0.65 |       0.10x |     -89.54% |
| ryml_yaml_tree_inplace                           |  241.63 |   9.74x |  873.99% |          0.64 |       0.10x |     -89.73% |
| ryml_yaml_tree_arena_nofilter_reserve            |  785.42 |  31.66x | 3065.93% |          0.20 |       0.03x |     -96.84% |
| ryml_yaml_tree_arena_nofilter                    |  780.86 |  31.48x | 3047.53% |          0.20 |       0.03x |     -96.82% |
| ryml_yaml_tree_arena_reuse_reserve               |  242.83 |   9.79x |  878.80% |          0.64 |       0.10x |     -89.78% |
| ryml_yaml_tree_arena_reuse                       |  241.31 |   9.73x |  872.68% |          0.64 |       0.10x |     -89.72% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  784.33 |  31.62x | 3061.51% |          0.20 |       0.03x |     -96.84% |
| ryml_yaml_tree_arena_reuse_nofilter              |  780.51 |  31.46x | 3046.13% |          0.20 |       0.03x |     -96.82% |
| ryml_yaml_tree_arena_reserve                     |  239.53 |   9.66x |  865.52% |          0.65 |       0.10x |     -89.64% |
| ryml_yaml_tree_arena                             |  242.09 |   9.76x |  875.83% |          0.64 |       0.10x |     -89.75% |
| libyaml_arena                                    |  145.78 |   5.88x |  487.62% |          1.07 |       0.17x |     -82.98% |
| libyaml_arena_reuse                              |  146.21 |   5.89x |  489.37% |          1.06 |       0.17x |     -83.03% |
| libfyaml_arena                                   |  169.56 |   6.83x |  583.47% |          0.92 |       0.15x |     -85.37% |
| yamlcpp_arena                                    |   24.81 |   1.00x |    0.00% |          6.26 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

