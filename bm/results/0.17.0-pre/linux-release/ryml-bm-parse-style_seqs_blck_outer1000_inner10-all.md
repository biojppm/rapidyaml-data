## parse benchmark: style_seqs_blck_outer1000_inner10

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-style_seqs_blck_outer1000_inner10-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-style_seqs_blck_outer1000_inner10-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: style_seqs_blck_outer1000_inner10

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-style_seqs_blck_outer1000_inner10-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-style_seqs_blck_outer1000_inner10-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_seqs_blck_outer1000_inner10: MB/s](./ryml-bm-parse-style_seqs_blck_outer1000_inner10-all-mega_bytes_per_second.png)](./ryml-bm-parse-style_seqs_blck_outer1000_inner10-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_seqs_blck_outer1000_inner10: CPU time](./ryml-bm-parse-style_seqs_blck_outer1000_inner10-all-cpu_time_ms.png)](./ryml-bm-parse-style_seqs_blck_outer1000_inner10-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                      parse benchmark: style_seqs_blck_outer1000_inner10                                     |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  151.95 |  25.55x | 2455.45% |          0.52 |       0.04x |     -96.09% |
| ryml_yaml_ievt_resize_inplace_nofilter           |   80.81 |  13.59x | 1259.08% |          0.98 |       0.07x |     -92.64% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  153.06 |  25.74x | 2474.19% |          0.52 |       0.04x |     -96.12% |
| ryml_yaml_ievt_resize_inplace_reuse              |  152.97 |  25.73x | 2472.64% |          0.52 |       0.04x |     -96.11% |
| ryml_yaml_ievt_resize_inplace_reserve            |  153.07 |  25.74x | 2474.32% |          0.52 |       0.04x |     -96.12% |
| ryml_yaml_ievt_resize_inplace                    |   80.87 |  13.60x | 1260.08% |          0.98 |       0.07x |     -92.65% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  163.59 |  27.51x | 2651.36% |          0.48 |       0.04x |     -96.37% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |   54.76 |   9.21x |  821.01% |          1.44 |       0.11x |     -89.14% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  163.96 |  27.58x | 2657.51% |          0.48 |       0.04x |     -96.37% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  163.84 |  27.56x | 2655.55% |          0.48 |       0.04x |     -96.37% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  163.67 |  27.53x | 2652.61% |          0.48 |       0.04x |     -96.37% |
| ryml_yaml_ievt_noresize_inplace                  |   82.86 |  13.94x | 1293.62% |          0.95 |       0.07x |     -92.82% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  140.85 |  23.69x | 2268.89% |          0.56 |       0.04x |     -95.78% |
| ryml_yaml_tree_inplace_nofilter                  |  112.65 |  18.95x | 1794.59% |          0.70 |       0.05x |     -94.72% |
| ryml_yaml_tree_inplace_reuse_reserve             |  141.31 |  23.77x | 2276.65% |          0.56 |       0.04x |     -95.79% |
| ryml_yaml_tree_inplace_reuse                     |  141.11 |  23.73x | 2273.17% |          0.56 |       0.04x |     -95.79% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  140.82 |  23.68x | 2268.40% |          0.56 |       0.04x |     -95.78% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  141.27 |  23.76x | 2275.89% |          0.56 |       0.04x |     -95.79% |
| ryml_yaml_tree_inplace_reserve                   |  141.16 |  23.74x | 2274.01% |          0.56 |       0.04x |     -95.79% |
| ryml_yaml_tree_inplace                           |  112.64 |  18.94x | 1794.37% |          0.70 |       0.05x |     -94.72% |
| ryml_yaml_tree_arena_nofilter_reserve            |  139.55 |  23.47x | 2246.96% |          0.57 |       0.04x |     -95.74% |
| ryml_yaml_tree_arena_nofilter                    |  111.64 |  18.78x | 1777.53% |          0.71 |       0.05x |     -94.67% |
| ryml_yaml_tree_arena_reuse_reserve               |  139.09 |  23.39x | 2239.26% |          0.57 |       0.04x |     -95.73% |
| ryml_yaml_tree_arena_reuse                       |  139.61 |  23.48x | 2248.04% |          0.57 |       0.04x |     -95.74% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  140.13 |  23.57x | 2256.66% |          0.56 |       0.04x |     -95.76% |
| ryml_yaml_tree_arena_reuse_nofilter              |  111.72 |  18.79x | 1778.90% |          0.71 |       0.05x |     -94.68% |
| ryml_yaml_tree_arena_reserve                     |  140.19 |  23.58x | 2257.76% |          0.56 |       0.04x |     -95.76% |
| ryml_yaml_tree_arena                             |  111.62 |  18.77x | 1777.32% |          0.71 |       0.05x |     -94.67% |
| libyaml_arena                                    |   49.24 |   8.28x |  728.07% |          1.60 |       0.12x |     -87.92% |
| libyaml_arena_reuse                              |   54.43 |   9.15x |  815.48% |          1.45 |       0.11x |     -89.08% |
| libfyaml_arena                                   |   26.95 |   4.53x |  353.30% |          2.93 |       0.22x |     -77.94% |
| yamlcpp_arena                                    |    5.95 |   1.00x |    0.00% |         13.27 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

