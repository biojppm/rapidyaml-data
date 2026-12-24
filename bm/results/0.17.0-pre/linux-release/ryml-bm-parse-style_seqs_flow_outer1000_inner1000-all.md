## parse benchmark: style_seqs_flow_outer1000_inner1000

<p>Data type benchmark results:</p>
<ul>
   <li><pre><a href='#ryml-bm-parse-style_seqs_flow_outer1000_inner1000-ryml_yaml_ievt_resize_inplace_nofilter_reserve'>ryml_yaml_ievt_resize_inplace_nofilter_reserve</a></pre></li> </ul>



<br/>
<br/>

---

<a id="ryml-bm-parse-style_seqs_flow_outer1000_inner1000-ryml_yaml_ievt_resize_inplace_nofilter_reserve"/>

### parse benchmark: style_seqs_flow_outer1000_inner1000

* Interactive html graphs
  * [MB/s](./ryml-bm-parse-style_seqs_flow_outer1000_inner1000-all-mega_bytes_per_second.html)
  * [CPU time](./ryml-bm-parse-style_seqs_flow_outer1000_inner1000-all-cpu_time_ms.html)

[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_seqs_flow_outer1000_inner1000: MB/s](./ryml-bm-parse-style_seqs_flow_outer1000_inner1000-all-mega_bytes_per_second.png)](./ryml-bm-parse-style_seqs_flow_outer1000_inner1000-all-mega_bytes_per_second.png)
[![/home/jpmag/proj/rapidyaml/build/linux-x86_64-gxx16-Release-17/bm/bm-results/ryml-bm-parse-style_seqs_flow_outer1000_inner1000: CPU time](./ryml-bm-parse-style_seqs_flow_outer1000_inner1000-all-cpu_time_ms.png)](./ryml-bm-parse-style_seqs_flow_outer1000_inner1000-all-cpu_time_ms.png)

```
+-----------------------------------------------------------------------------------------------------------------------------+
|                                     parse benchmark: style_seqs_flow_outer1000_inner1000                                    |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| function                                         |    MB/s | MB/s(x) |  MB/s(%) | cpu time (ms) | cpu time(x) | cpu time(%) |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
| ryml_yaml_ievt_resize_inplace_nofilter_reserve   |  141.59 |  41.73x | 4072.86% |         27.50 |       0.02x |     -97.60% |
| ryml_yaml_ievt_resize_inplace_nofilter           |   76.80 |  22.63x | 2163.25% |         50.71 |       0.04x |     -95.58% |
| ryml_yaml_ievt_resize_inplace_reuse_nofilter     |  142.58 |  42.02x | 4101.97% |         27.31 |       0.02x |     -97.62% |
| ryml_yaml_ievt_resize_inplace_reuse              |  132.78 |  39.13x | 3813.24% |         29.33 |       0.03x |     -97.44% |
| ryml_yaml_ievt_resize_inplace_reserve            |  133.73 |  39.41x | 3841.21% |         29.12 |       0.03x |     -97.46% |
| ryml_yaml_ievt_resize_inplace                    |   77.06 |  22.71x | 2171.03% |         50.53 |       0.04x |     -95.60% |
| ryml_yaml_ievt_noresize_inplace_nofilter_reserve |  154.66 |  45.58x | 4457.81% |         25.18 |       0.02x |     -97.81% |
| ryml_yaml_ievt_noresize_inplace_nofilter         |   53.67 |  15.82x | 1481.81% |         72.55 |       0.06x |     -93.68% |
| ryml_yaml_ievt_noresize_inplace_reuse_nofilter   |  154.17 |  45.43x | 4443.43% |         25.26 |       0.02x |     -97.80% |
| ryml_yaml_ievt_noresize_inplace_reuse            |  154.86 |  45.64x | 4463.81% |         25.15 |       0.02x |     -97.81% |
| ryml_yaml_ievt_noresize_inplace_reserve          |  154.41 |  45.51x | 4450.55% |         25.22 |       0.02x |     -97.80% |
| ryml_yaml_ievt_noresize_inplace                  |   79.14 |  23.32x | 2232.40% |         49.20 |       0.04x |     -95.71% |
| ryml_yaml_tree_inplace_nofilter_reserve          |   79.53 |  23.44x | 2243.90% |         48.96 |       0.04x |     -95.73% |
| ryml_yaml_tree_inplace_nofilter                  |   55.17 |  16.26x | 1526.01% |         70.58 |       0.06x |     -93.85% |
| ryml_yaml_tree_inplace_reuse_reserve             |  109.78 |  32.35x | 3135.38% |         35.47 |       0.03x |     -96.91% |
| ryml_yaml_tree_inplace_reuse                     |  109.53 |  32.28x | 3127.92% |         35.55 |       0.03x |     -96.90% |
| ryml_yaml_tree_inplace_reuse_nofilter_reserve    |  110.25 |  32.49x | 3149.21% |         35.32 |       0.03x |     -96.92% |
| ryml_yaml_tree_inplace_reuse_nofilter            |  110.29 |  32.50x | 3150.25% |         35.31 |       0.03x |     -96.92% |
| ryml_yaml_tree_inplace_reserve                   |   85.44 |  25.18x | 2418.01% |         45.58 |       0.04x |     -96.03% |
| ryml_yaml_tree_inplace                           |   63.28 |  18.65x | 1764.78% |         61.54 |       0.05x |     -94.64% |
| ryml_yaml_tree_arena_nofilter_reserve            |   86.66 |  25.54x | 2454.04% |         44.93 |       0.04x |     -96.08% |
| ryml_yaml_tree_arena_nofilter                    |   67.84 |  19.99x | 1899.29% |         57.40 |       0.05x |     -95.00% |
| ryml_yaml_tree_arena_reuse_reserve               |  108.40 |  31.95x | 3094.64% |         35.92 |       0.03x |     -96.87% |
| ryml_yaml_tree_arena_reuse                       |  108.70 |  32.03x | 3103.46% |         35.82 |       0.03x |     -96.88% |
| ryml_yaml_tree_arena_reuse_nofilter_reserve      |  109.31 |  32.21x | 3121.32% |         35.62 |       0.03x |     -96.90% |
| ryml_yaml_tree_arena_reuse_nofilter              |   68.21 |  20.10x | 1910.32% |         57.08 |       0.05x |     -95.03% |
| ryml_yaml_tree_arena_reserve                     |   88.46 |  26.07x | 2506.90% |         44.02 |       0.04x |     -96.16% |
| ryml_yaml_tree_arena                             |   71.77 |  21.15x | 2015.17% |         54.26 |       0.05x |     -95.27% |
| libyaml_arena                                    |   20.97 |   6.18x |  518.08% |        185.67 |       0.16x |     -83.82% |
| libyaml_arena_reuse                              |   30.10 |   8.87x |  787.15% |        129.36 |       0.11x |     -88.73% |
| libfyaml_arena                                   |   14.74 |   4.34x |  334.29% |        264.25 |       0.23x |     -76.97% |
| yamlcpp_arena                                    |    3.39 |   1.00x |    0.00% |       1147.59 |       1.00x |       0.00% |
+--------------------------------------------------+---------+---------+----------+---------------+-------------+-------------+
```

