## parse benchmark: style_seqs_blck_outer1000_inner100

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-style_seqs_blck_outer1000_inner100-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-style_seqs_blck_outer1000_inner100-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: style_seqs_blck_outer1000_inner100

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-style_seqs_blck_outer1000_inner100-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-style_seqs_blck_outer1000_inner100-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_seqs_blck_outer1000_inner100: MB/s](./ryml-bm-parse-style_seqs_blck_outer1000_inner100-all-mega_bytes_per_second.png)](./ryml-bm-parse-style_seqs_blck_outer1000_inner100-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_seqs_blck_outer1000_inner100: CPU time](./ryml-bm-parse-style_seqs_blck_outer1000_inner100-all-cpu_time_ms.png)](./ryml-bm-parse-style_seqs_blck_outer1000_inner100-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                     parse benchmark: style_seqs_blck_outer1000_inner100                                     |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  160.43 |  27.81x | 2681.15% |          4.92 |       0.04x |     -96.40% |
| ryml_yaml_ievt_resize_inplace_nofilter           |   85.52 |  14.83x | 1382.52% |          9.23 |       0.07x |     -93.25% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  160.88 |  27.89x | 2688.85% |          4.90 |       0.04x |     -96.41% |
| ryml_yaml_ievt_resize_inplace_reuse              |  161.35 |  27.97x | 2697.11% |          4.89 |       0.04x |     -96.42% |
| ryml_yaml_ievt_resize_inplace_reserve            |  161.14 |  27.93x | 2693.34% |          4.90 |       0.04x |     -96.42% |
| ryml_yaml_ievt_resize_inplace                    |   85.72 |  14.86x | 1386.01% |          9.20 |       0.07x |     -93.27% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  175.74 |  30.46x | 2946.41% |          4.49 |       0.03x |     -96.72% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |   59.26 |  10.27x |  927.37% |         13.31 |       0.10x |     -90.27% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  175.71 |  30.46x | 2946.00% |          4.49 |       0.03x |     -96.72% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  175.90 |  30.49x | 2949.33% |          4.49 |       0.03x |     -96.72% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  175.69 |  30.46x | 2945.60% |          4.49 |       0.03x |     -96.72% |
| ryml_yaml_ievt_noresize_inplace                  |   88.48 |  15.34x | 1433.82% |          8.92 |       0.07x |     -93.48% |
| ryml_yaml_tree_inplace_nofilter_reserve          |  141.46 |  24.52x | 2352.23% |          5.58 |       0.04x |     -95.92% |
| ryml_yaml_tree_inplace_nofilter                  |  127.32 |  22.07x | 2107.09% |          6.20 |       0.05x |     -95.47% |
| ryml_yaml_tree_inplace_reuse_reserve             |  151.53 |  26.27x | 2526.89% |          5.21 |       0.04x |     -96.19% |
| ryml_yaml_tree_inplace_reuse                     |  151.26 |  26.22x | 2522.13% |          5.22 |       0.04x |     -96.19% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  150.30 |  26.05x | 2505.43% |          5.25 |       0.04x |     -96.16% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  151.12 |  26.20x | 2519.71% |          5.22 |       0.04x |     -96.18% |
| ryml_yaml_tree_inplace_reserve                   |  142.18 |  24.65x | 2364.71% |          5.55 |       0.04x |     -95.94% |
| ryml_yaml_tree_inplace                           |  129.96 |  22.53x | 2152.95% |          6.07 |       0.04x |     -95.56% |
| ryml_yaml_tree_arena_nofilter_reserve            |  139.78 |  24.23x | 2323.07% |          5.64 |       0.04x |     -95.87% |
| ryml_yaml_tree_arena_nofilter                    |  128.42 |  22.26x | 2126.24% |          6.14 |       0.04x |     -95.51% |
| ryml_yaml_tree_arena_reuse_reserve               |  149.68 |  25.95x | 2494.78% |          5.27 |       0.04x |     -96.15% |
| ryml_yaml_tree_arena_reuse                       |  149.97 |  26.00x | 2499.82% |          5.26 |       0.04x |     -96.15% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  149.47 |  25.91x | 2491.17% |          5.28 |       0.04x |     -96.14% |
| ryml_yaml_tree_arena_reuse_nofilter              |  128.64 |  22.30x | 2130.08% |          6.13 |       0.04x |     -95.52% |
| ryml_yaml_tree_arena_reserve                     |  139.69 |  24.22x | 2321.63% |          5.65 |       0.04x |     -95.87% |
| ryml_yaml_tree_arena                             |  128.62 |  22.30x | 2129.59% |          6.13 |       0.04x |     -95.51% |
| libyaml_arena                                    |   50.50 |   8.75x |  775.48% |         15.62 |       0.11x |     -88.58% |
| libyaml_arena_reuse                              |   57.81 |  10.02x |  902.23% |         13.65 |       0.10x |     -90.02% |
| libfyaml_arena                                   |   28.08 |   4.87x |  386.85% |         28.09 |       0.21x |     -79.46% |
| yamlcpp_arena                                    |    5.77 |   1.00x |    0.00% |        136.77 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

