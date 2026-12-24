## parse benchmark: seq-c256

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-seq-c256-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-seq-c256-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: seq-c256

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-seq-c256-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-seq-c256-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-c256: MB/s](./ryml-bm-parse-seq-c256-all-mega_bytes_per_second.png)](./ryml-bm-parse-seq-c256-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-seq-c256: CPU time](./ryml-bm-parse-seq-c256-all-cpu_time_ms.png)](./ryml-bm-parse-seq-c256-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                  parse benchmark: seq-c256                                                  |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  441.85 |  31.75x | 3074.53% |          1.76 |       0.03x |     -96.85% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  224.11 |  16.10x | 1510.12% |          3.47 |       0.06x |     -93.79% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  446.42 |  32.07x | 3107.31% |          1.74 |       0.03x |     -96.88% |
| ryml_yaml_ievt_resize_inplace_reuse              |  434.12 |  31.19x | 3018.95% |          1.79 |       0.03x |     -96.79% |
| ryml_yaml_ievt_resize_inplace_reserve            |  448.91 |  32.25x | 3125.21% |          1.73 |       0.03x |     -96.90% |
| ryml_yaml_ievt_resize_inplace                    |  218.03 |  15.66x | 1466.46% |          3.56 |       0.06x |     -93.62% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  440.08 |  31.62x | 3061.81% |          1.77 |       0.03x |     -96.84% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  150.81 |  10.84x |  983.54% |          5.15 |       0.09x |     -90.77% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  449.69 |  32.31x | 3130.83% |          1.73 |       0.03x |     -96.90% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  448.98 |  32.26x | 3125.75% |          1.73 |       0.03x |     -96.90% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  449.14 |  32.27x | 3126.85% |          1.73 |       0.03x |     -96.90% |
| ryml_yaml_ievt_noresize_inplace                  |  224.00 |  16.09x | 1509.34% |          3.47 |       0.06x |     -93.79% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  439.01 |  31.54x | 3054.11% |          1.77 |       0.03x |     -96.83% |
| ryml_yaml_tree_inplace_nofilter                  |  438.34 |  31.49x | 3049.27% |          1.77 |       0.03x |     -96.82% |
| ryml_yaml_tree_inplace_reuse_reserve             |  440.77 |  31.67x | 3066.75% |          1.76 |       0.03x |     -96.84% |
| ryml_yaml_tree_inplace_reuse                     |  449.09 |  32.27x | 3126.53% |          1.73 |       0.03x |     -96.90% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  449.44 |  32.29x | 3129.05% |          1.73 |       0.03x |     -96.90% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  449.10 |  32.27x | 3126.58% |          1.73 |       0.03x |     -96.90% |
| ryml_yaml_tree_inplace_reserve                   |  447.69 |  32.16x | 3116.43% |          1.74 |       0.03x |     -96.89% |
| ryml_yaml_tree_inplace                           |  448.09 |  32.19x | 3119.33% |          1.73 |       0.03x |     -96.89% |
| ryml_yaml_tree_arena_nofilter_reserve            |  433.00 |  31.11x | 3010.91% |          1.79 |       0.03x |     -96.79% |
| ryml_yaml_tree_arena_nofilter                    |  437.28 |  31.42x | 3041.65% |          1.78 |       0.03x |     -96.82% |
| ryml_yaml_tree_arena_reuse_reserve               |  436.15 |  31.34x | 3033.54% |          1.78 |       0.03x |     -96.81% |
| ryml_yaml_tree_arena_reuse                       |  434.48 |  31.22x | 3021.55% |          1.79 |       0.03x |     -96.80% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  436.08 |  31.33x | 3033.04% |          1.78 |       0.03x |     -96.81% |
| ryml_yaml_tree_arena_reuse_nofilter              |  434.99 |  31.25x | 3025.23% |          1.79 |       0.03x |     -96.80% |
| ryml_yaml_tree_arena_reserve                     |  438.76 |  31.52x | 3052.30% |          1.77 |       0.03x |     -96.83% |
| ryml_yaml_tree_arena                             |  434.05 |  31.18x | 3018.43% |          1.79 |       0.03x |     -96.79% |
| libyaml_arena                                    |   92.97 |   6.68x |  567.96% |          8.36 |       0.15x |     -85.03% |
| libyaml_arena_reuse                              |   93.15 |   6.69x |  569.22% |          8.34 |       0.15x |     -85.06% |
| libfyaml_arena                                   |  173.41 |  12.46x | 1145.87% |          4.48 |       0.08x |     -91.97% |
| yamlcpp_arena                                    |   13.92 |   1.00x |    0.00% |         55.82 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

