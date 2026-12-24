## parse benchmark: syn-noesc

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-syn-noesc-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-syn-noesc-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: syn-noesc

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-syn-noesc-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-syn-noesc-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-syn-noesc: MB/s](./ryml-bm-parse-syn-noesc-all-mega_bytes_per_second.png)](./ryml-bm-parse-syn-noesc-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-syn-noesc: CPU time](./ryml-bm-parse-syn-noesc-all-cpu_time_ms.png)](./ryml-bm-parse-syn-noesc-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                                  parse benchmark: syn-noesc                                                 |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  682.29 |  41.13x | 4012.93% |          1.39 |       0.02x |     -97.57% |
| ryml_yaml_ievt_resize_inplace_nofilter           |  352.27 |  21.24x | 2023.57% |          2.70 |       0.05x |     -95.29% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  677.52 |  40.84x | 3984.21% |          1.40 |       0.02x |     -97.55% |
| ryml_yaml_ievt_resize_inplace_reuse              |  689.69 |  41.58x | 4057.59% |          1.38 |       0.02x |     -97.59% |
| ryml_yaml_ievt_resize_inplace_reserve            |  680.01 |  40.99x | 3999.24% |          1.40 |       0.02x |     -97.56% |
| ryml_yaml_ievt_resize_inplace                    |  357.05 |  21.52x | 2052.37% |          2.66 |       0.05x |     -95.35% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  618.58 |  37.29x | 3628.89% |          1.54 |       0.03x |     -97.32% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |  211.74 |  12.76x | 1176.39% |          4.49 |       0.08x |     -92.17% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  635.90 |  38.33x | 3733.32% |          1.49 |       0.03x |     -97.39% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  632.70 |  38.14x | 3714.04% |          1.50 |       0.03x |     -97.38% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  629.24 |  37.93x | 3693.16% |          1.51 |       0.03x |     -97.36% |
| ryml_yaml_ievt_noresize_inplace                  |  318.93 |  19.23x | 1822.59% |          2.98 |       0.05x |     -94.80% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  605.33 |  36.49x | 3549.03% |          1.57 |       0.03x |     -97.26% |
| ryml_yaml_tree_inplace_nofilter                  |  611.55 |  36.87x | 3586.51% |          1.55 |       0.03x |     -97.29% |
| ryml_yaml_tree_inplace_reuse_reserve             |  610.64 |  36.81x | 3581.06% |          1.56 |       0.03x |     -97.28% |
| ryml_yaml_tree_inplace_reuse                     |  609.79 |  36.76x | 3575.92% |          1.56 |       0.03x |     -97.28% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  610.59 |  36.81x | 3580.72% |          1.56 |       0.03x |     -97.28% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  611.44 |  36.86x | 3585.89% |          1.55 |       0.03x |     -97.29% |
| ryml_yaml_tree_inplace_reserve                   |  610.33 |  36.79x | 3579.18% |          1.56 |       0.03x |     -97.28% |
| ryml_yaml_tree_inplace                           |  603.62 |  36.39x | 3538.70% |          1.57 |       0.03x |     -97.25% |
| ryml_yaml_tree_arena_nofilter_reserve            |  587.22 |  35.40x | 3439.86% |          1.62 |       0.03x |     -97.18% |
| ryml_yaml_tree_arena_nofilter                    |  586.75 |  35.37x | 3437.06% |          1.62 |       0.03x |     -97.17% |
| ryml_yaml_tree_arena_reuse_reserve               |  584.15 |  35.21x | 3421.38% |          1.63 |       0.03x |     -97.16% |
| ryml_yaml_tree_arena_reuse                       |  561.46 |  33.85x | 3284.58% |          1.69 |       0.03x |     -97.05% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  572.67 |  34.52x | 3352.15% |          1.66 |       0.03x |     -97.10% |
| ryml_yaml_tree_arena_reuse_nofilter              |  581.66 |  35.06x | 3406.32% |          1.63 |       0.03x |     -97.15% |
| ryml_yaml_tree_arena_reserve                     |  574.83 |  34.65x | 3365.16% |          1.65 |       0.03x |     -97.11% |
| ryml_yaml_tree_arena                             |  588.16 |  35.46x | 3445.56% |          1.62 |       0.03x |     -97.18% |
| libyaml_arena                                    |   88.94 |   5.36x |  436.16% |         10.68 |       0.19x |     -81.35% |
| libyaml_arena_reuse                              |   90.09 |   5.43x |  443.10% |         10.55 |       0.18x |     -81.59% |
| libfyaml_arena                                   |    0.64 |   0.04x |  -96.14% |       1483.50 |      25.90x |    2490.10% |
| yamlcpp_arena                                    |   16.59 |   1.00x |    0.00% |         57.28 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

