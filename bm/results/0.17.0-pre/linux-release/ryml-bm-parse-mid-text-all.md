## parse benchmark: mid-text

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-mid-text-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-mid-text-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: mid-text

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-mid-text-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-mid-text-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-mid-text: MB/s](./ryml-bm-parse-mid-text-all-mega_bytes_per_second.png)](./ryml-bm-parse-mid-text-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-mid-text: CPU time](./ryml-bm-parse-mid-text-all-cpu_time_ms.png)](./ryml-bm-parse-mid-text-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                  parse benchmark: mid-text                                                  |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  239.11 |  31.38x | 3038.42% |          2.67 |       0.03x |     -96.81% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  125.28 |  16.44x | 1544.41% |          5.10 |       0.06x |     -93.92% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  239.42 |  31.42x | 3042.48% |          2.67 |       0.03x |     -96.82% |
| ryml_yaml_ievt_resize_inplace_reuse              |  239.49 |  31.43x | 3043.42% |          2.67 |       0.03x |     -96.82% |
| ryml_yaml_ievt_resize_inplace_reserve            |  239.67 |  31.46x | 3045.78% |          2.67 |       0.03x |     -96.82% |
| ryml_yaml_ievt_resize_inplace                    |  125.80 |  16.51x | 1551.12% |          5.08 |       0.06x |     -93.94% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  255.23 |  33.50x | 3250.03% |          2.50 |       0.03x |     -97.01% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |   85.52 |  11.23x | 1022.51% |          7.48 |       0.09x |     -91.09% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  256.10 |  33.61x | 3261.41% |          2.50 |       0.03x |     -97.03% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  255.59 |  33.55x | 3254.66% |          2.50 |       0.03x |     -97.02% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  255.70 |  33.56x | 3256.12% |          2.50 |       0.03x |     -97.02% |
| ryml_yaml_ievt_noresize_inplace                  |  128.72 |  16.89x | 1589.46% |          4.97 |       0.06x |     -94.08% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  240.54 |  31.57x | 3057.10% |          2.66 |       0.03x |     -96.83% |
| ryml_yaml_tree_inplace_nofilter                  |  240.82 |  31.61x | 3060.87% |          2.65 |       0.03x |     -96.84% |
| ryml_yaml_tree_inplace_reuse_reserve             |  241.16 |  31.65x | 3065.26% |          2.65 |       0.03x |     -96.84% |
| ryml_yaml_tree_inplace_reuse                     |  240.57 |  31.58x | 3057.61% |          2.66 |       0.03x |     -96.83% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  232.77 |  30.55x | 2955.17% |          2.75 |       0.03x |     -96.73% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  215.78 |  28.32x | 2732.15% |          2.96 |       0.04x |     -96.47% |
| ryml_yaml_tree_inplace_reserve                   |  232.65 |  30.54x | 2953.56% |          2.75 |       0.03x |     -96.73% |
| ryml_yaml_tree_inplace                           |  233.83 |  30.69x | 2969.11% |          2.73 |       0.03x |     -96.74% |
| ryml_yaml_tree_arena_nofilter_reserve            |  229.68 |  30.15x | 2914.57% |          2.78 |       0.03x |     -96.68% |
| ryml_yaml_tree_arena_nofilter                    |  230.25 |  30.22x | 2922.05% |          2.78 |       0.03x |     -96.69% |
| ryml_yaml_tree_arena_reuse_reserve               |  229.73 |  30.15x | 2915.24% |          2.78 |       0.03x |     -96.68% |
| ryml_yaml_tree_arena_reuse                       |  229.42 |  30.11x | 2911.17% |          2.79 |       0.03x |     -96.68% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  229.55 |  30.13x | 2912.89% |          2.79 |       0.03x |     -96.68% |
| ryml_yaml_tree_arena_reuse_nofilter              |  214.83 |  28.20x | 2719.72% |          2.98 |       0.04x |     -96.45% |
| ryml_yaml_tree_arena_reserve                     |  226.89 |  29.78x | 2878.03% |          2.82 |       0.03x |     -96.64% |
| ryml_yaml_tree_arena                             |  230.03 |  30.19x | 2919.17% |          2.78 |       0.03x |     -96.69% |
| libyaml_arena                                    |   51.41 |   6.75x |  574.82% |         12.43 |       0.15x |     -85.18% |
| libyaml_arena_reuse                              |   59.62 |   7.83x |  682.50% |         10.72 |       0.13x |     -87.22% |
| libfyaml_arena                                   |    0.08 |   0.01x |  -98.98% |       8187.50 |      97.57x |    9657.45% |
| yamlcpp_arena                                    |    7.62 |   1.00x |    0.00% |         83.91 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

