## parse benchmark: dq-prefix1

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-dq-prefix1-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-dq-prefix1-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: dq-prefix1

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-dq-prefix1-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-dq-prefix1-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dq-prefix1: MB/s](./ryml-bm-parse-dq-prefix1-all-mega_bytes_per_second.png)](./ryml-bm-parse-dq-prefix1-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-dq-prefix1: CPU time](./ryml-bm-parse-dq-prefix1-all-cpu_time_ms.png)](./ryml-bm-parse-dq-prefix1-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                 parse benchmark: dq-prefix1                                                 |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   | 1164.93 |  48.00x | 4699.98% |          0.53 |       0.02x |     -97.92% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  586.94 |  24.18x | 2318.42% |          1.06 |       0.04x |     -95.87% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     | 1161.34 |  47.85x | 4685.23% |          0.54 |       0.02x |     -97.91% |
| ryml_yaml_ievt_resize_inplace_reuse              |  377.49 |  15.55x | 1455.42% |          1.65 |       0.06x |     -93.57% |
| ryml_yaml_ievt_resize_inplace_reserve            |  378.90 |  15.61x | 1461.24% |          1.64 |       0.06x |     -93.59% |
| ryml_yaml_ievt_resize_inplace                    |  188.40 |   7.76x |  676.30% |          3.30 |       0.13x |     -87.12% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  913.41 |  37.64x | 3663.64% |          0.68 |       0.03x |     -97.34% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  304.33 |  12.54x | 1153.96% |          2.04 |       0.08x |     -92.03% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  912.86 |  37.61x | 3661.36% |          0.68 |       0.03x |     -97.34% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  312.97 |  12.90x | 1189.57% |          1.99 |       0.08x |     -92.25% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  311.68 |  12.84x | 1184.24% |          2.00 |       0.08x |     -92.21% |
| ryml_yaml_ievt_noresize_inplace                  |  155.08 |   6.39x |  539.01% |          4.01 |       0.16x |     -84.35% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  901.10 |  37.13x | 3612.90% |          0.69 |       0.03x |     -97.31% |
| ryml_yaml_tree_inplace_nofilter                  |  910.43 |  37.51x | 3651.37% |          0.68 |       0.03x |     -97.33% |
| ryml_yaml_tree_inplace_reuse_reserve             |  302.43 |  12.46x | 1146.13% |          2.06 |       0.08x |     -91.98% |
| ryml_yaml_tree_inplace_reuse                     |  307.22 |  12.66x | 1165.87% |          2.02 |       0.08x |     -92.10% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  909.86 |  37.49x | 3648.98% |          0.68 |       0.03x |     -97.33% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  907.21 |  37.38x | 3638.10% |          0.69 |       0.03x |     -97.32% |
| ryml_yaml_tree_inplace_reserve                   |  307.02 |  12.65x | 1165.06% |          2.03 |       0.08x |     -92.10% |
| ryml_yaml_tree_inplace                           |  304.98 |  12.57x | 1156.66% |          2.04 |       0.08x |     -92.04% |
| ryml_yaml_tree_arena_nofilter_reserve            |  878.54 |  36.20x | 3519.94% |          0.71 |       0.03x |     -97.24% |
| ryml_yaml_tree_arena_nofilter                    |  878.59 |  36.20x | 3520.16% |          0.71 |       0.03x |     -97.24% |
| ryml_yaml_tree_arena_reuse_reserve               |  297.60 |  12.26x | 1126.24% |          2.09 |       0.08x |     -91.84% |
| ryml_yaml_tree_arena_reuse                       |  302.10 |  12.45x | 1144.79% |          2.06 |       0.08x |     -91.97% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  875.69 |  36.08x | 3508.19% |          0.71 |       0.03x |     -97.23% |
| ryml_yaml_tree_arena_reuse_nofilter              |  864.28 |  35.61x | 3461.18% |          0.72 |       0.03x |     -97.19% |
| ryml_yaml_tree_arena_reserve                     |  300.58 |  12.38x | 1138.49% |          2.07 |       0.08x |     -91.93% |
| ryml_yaml_tree_arena                             |  302.18 |  12.45x | 1145.09% |          2.06 |       0.08x |     -91.97% |
| libyaml_arena                                    |  230.10 |   9.48x |  848.11% |          2.70 |       0.11x |     -89.45% |
| libyaml_arena_reuse                              |  229.63 |   9.46x |  846.15% |          2.71 |       0.11x |     -89.43% |
| libfyaml_arena                                   |  109.48 |   4.51x |  351.10% |          5.68 |       0.22x |     -77.83% |
| yamlcpp_arena                                    |   24.27 |   1.00x |    0.00% |         25.62 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

